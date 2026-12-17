# Packet_2026-12-14_06 — Answer

Format per rule: **Rule** | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity
"NG" = number not given. "(tmbw)" = transcript may be wrong.
General note: several CNBC-TV18 articles (V1, V5, V24) carry the same feed items (NIIT buyback, Rubicon VAI, Sun Pharma–Organon). They are covered once in full (V1/V24) and noted as duplicates elsewhere.

---

### Video 1: Bharat Electronics shares lead Nifty 50 losses on Tuesday - Here is the key trigger why | CNBC-TV18 market (article) | cnbctv18-20050293
Useful: PARTLY
A. Key points
1. BEL was the top Nifty 50 loser on Tue 8 Dec: down >4% intraday, ₹406.3 (−3.5%) at the time of the report.
2. Trigger: the BEL–L&T JV was outbid on the ₹15,000 cr AMCA (5th-gen fighter) prototype project by the Bharat Forge + BEML + Data Patterns consortium, which priced aggressively.
3. CLSA: the financial impact is limited because prototype revenue is immaterial against the existing order books of BEL and L&T.
4. Volume: 1.35 cr shares traded in the first hour vs a 20-day average of 26 lakh for the same time window, i.e. ~5.2x.
5. Duplicate feed items: NIIT Learning buyback of up to 82.5 lakh shares at ₹220; Rubicon Research got USFDA VAI for Satara; Sun Pharma completed the Organon acquisition (now top-25 global pharma by mcap); Juniper Green got a 25-year PPA with GUVNL for 50 MW wind.
B. Rules
- **R1 Order-loss panic fade (rewritten).** Long a large-cap after news of a lost bid/order when the first-hour volume is ≥5x its 20-day average for the same window, the intraday fall is ≥3.5%, and a broker calls the financial impact immaterial. | swing | NSE cash (large caps) | intraday → 1–5 days | buy at the close of the event day, or the next open | NG (suggest: below the event-day low) | NG (test day+1/+3/+5 returns) | news = lost bid/order; broker says "immaterial" | 1-min/15-min volume, 20D same-window volume, news timestamps | yes | none (inferred setup, not a speaker claim) | medium
- **R2 Fixed-price buyback arbitrage.** Buy below the tender price after a fixed-price buyback is approved, then tender. | other (event) | NSE cash | until record date + settlement | market price < ₹220 (NIIT example) | NG | tender into the buyback / sell after acceptance | acceptance ratio NG; mode (tender vs open market) NG | buyback price, size, record date, historical acceptance ratios | yes | NG | medium
- **R3 USFDA VAI → long pharma.** | positional | NSE pharma | NG | buy on the VAI announcement | NG | NG | facility must matter to revenue (share NG) | USFDA classification dates, price data | yes (event study) | NG | low
C. Forecasts: none.
D. Comment: The volume multiple is the only hard number, and it really is ~5x (1.35 cr / 26 lakh). Gemini's entry ("avoid shorting or look for recovery") was not testable, so R1 rewrites it. Buyback profit depends on the acceptance ratio, which the article does not give.

### Video 2: Sensex Today | Stock Market LIVE Updates: GIFT Nifty trades higher; Brent slips below $90 | CNBC-TV18 market (article) | cnbctv18-20050103
Useful: PARTLY
A. Key points
1. Navin Fluorine board to consider a stock split on 11 Dec 2026.
2. Apollo Micro Systems received 5 DRDO ToTs on 7 Dec (2 for Pralay, 3 for computing/navigation).
3. UPL dropped its February restructuring. New composite deal: equity of ₹4,692 cr plus $150 m (~₹1,393 cr) cash to Upswing Trust.
4. Canara Bank raised lending rates by 10 bps across tenors.
5. L&T Energy GreenTech + Torrent Power JV: 10 KTPA green hydrogen plant at IOC Panipat.
6. Aster DM: first Trivandrum hospital in Feb 2027 (₹555 cr). Block deal of 1.58 cr shares (1.82%) worth ₹1,221 cr at ₹771.
7. Tata Steel open offer for 26% of APL Apollo: opens 15 Jan, closes 29 Jan 2027.
8. Copper near $12,300/t ahead of the Fed decision → watch cable/wire stocks (RR Kabel, KEI, Polycab).
9. Sudarshan Sukhani: long Dr Reddy's with stop ₹1,350.
B. Rules
- **R1 Dr Reddy's long (Sukhani).** | swing | NSE cash | NG | NG | ₹1,350 | NG | NG | daily price | partly | none | medium
- **R2 Copper recovery → cable/wire longs.** Long RR Kabel/KEI/Polycab when LME copper recovers (level ~$12,300/t). | positional | NSE cash | NG | NG | NG | NG | copper trend before a Fed decision | LME copper, stock prices | partly (copper–stock correlation) | none | low
- **R3 Open-offer window tracking (APL Apollo, 15–29 Jan 2027).** | other (event) | NSE cash | 15–29 Jan 2027 | NG | NG | NG | offer price NG | open-offer price, market price | partly | none | low
- **R4 Stock-split board meeting (Navin Fluorine, 11 Dec).** Event study around the date. | other (event) | NSE cash | ±5 days | NG | NG | NG | — | split dates, prices | yes | none | low
C. Forecasts: Aster DM Trivandrum opening Feb 2027; APL Apollo open offer 15–29 Jan 2027.
D. Comment: Mostly news with no numbers for entry or exit. The block deal at ₹771 is a reference level worth recording. The other Gemini "rules" (DRDO ToT, JV, hospital) are just news-to-buy with no edge defined.

### Video 3: After an 85% surge in 6 months, HSBC sees another 28% upside in jewellery stock Kalyan Jewellers; up 878% in 5 years | LiveMint markets (article) | livemint-11795857586886
Useful: PARTLY
A. Key points
1. HSBC: Buy, target ₹830 (28% upside → implied CMP ≈ ₹648).
2. Catalyst: the regional affordable brand "ATM" (Akshaya Thanga Maligai), not yet fully in estimates.
3. ATM making charges capped ~10%: lower gross margin, higher volume.
4. First ATM store T. Nagar, Chennai (Aug 2026); 2 more stores in each of the Dec and Mar quarters.
5. Chennai channel checks: lower average bill value (gold easing) but higher footfall and grams bought; old-gold exchange is 40–70% of purchases; monthly schemes drive customer acquisition.
6. MCX gold ₹1,25,350/10 g (27 Nov) vs a record ₹1,80,779 (29 Jan) → −30.7%.
B. Rules
- **R1 Kalyan long to HSBC target.** | positional | NSE cash | NG (brokerage targets usually 12 m) | CMP (~₹648 implied) | NG | ₹830 | ATM store rollout on schedule | price, store count | partly | CLAIM: 28% upside | medium
- **R2 Falling-gold jeweller volume thesis.** When gold falls sharply, jeweller volume (grams) rises even as bill value falls. Test jeweller SSSG vs gold price change. | investing | NSE jewellers | quarterly | NG | NG | NG | gold −X% (NG) | quarterly SSSG, gold price | yes | CLAIM (channel check) | medium
C. Forecasts: Kalyan ₹830 (HSBC, ~12 m from late Nov 2026); 2 ATM stores in Dec-qtr and 2 in Mar-qtr 2027.
D. Comment: A 31% fall in MCX gold since January is a big macro fact; verify it. The rule is a brokerage call, not a setup.

### Video 4: Global cues, rising crude oil prices drag Sensex 852 points lower; Nifty slips below 25,700 | CNBC-TV18 market (article) | cnbctv18-20046482
Useful: PARTLY
A. Key points
1. Sensex −852; Nifty below 25,700 on global cues and higher crude.
2. Tata Steel: "buy on declines" near the crucial ₹150–155 support / basing-out pattern.
3. Force Motors +5% after 6 straight months of >20% growth (growth metric NG; likely monthly sales YoY).
4. Adani Ports +2% on healthy November volume growth (% NG).
B. Rules
- **R1 Tata Steel buy on declines at ₹150–155.** | swing/positional | NSE cash | NG | ₹150–155 | NG (suggest: daily close < ₹150) | NG | basing pattern | daily OHLC | yes | none | medium
- **R2 Consecutive-month growth streak momentum.** Long when monthly sales growth is >20% YoY for 6 consecutive months. | positional | NSE auto | monthly | at the 6th-month print | NG | NG | metric NG (assume volumes) | monthly sales data | yes | none | medium
- **R3 Monthly volume-update long (Adani Ports).** | swing | NSE cash | 1–5 days | on the monthly update | NG | NG | "healthy" growth, % NG | monthly cargo data | partly | none | low
C. Forecasts: none.
D. Comment: R2 is the most testable idea here (streak length plus growth threshold), but the growth metric must be defined. "Healthy volume growth" has no number.

### Video 5: Nifty 500: Siemens Energy India jumps 7% as profit surges 82%; LG Electronics falls on block deal | CNBC-TV18 market (article) | cnbctv18-20041710
Useful: PARTLY
A. Key points
1. Jupiter Wagons +9% at open. Woojin high-speed-train JV; ₹3,000–4,000 cr/yr passenger-rail revenue targeted; ₹1,000 cr capex over 3 years from internal funds; ₹8,000–10,000 cr revenue by FY30 at 16–17% margin.
2. Siemens Energy India +7%. Q4 PAT +82% YoY to ₹653 cr, revenue +30.5% to ₹3,453 cr, EBITDA +72% to ₹822 cr, margin 23.8% (checks out).
3. Schaeffler +4.5% on a block deal: 1.01 cr shares (6.5%), ₹3,549 cr at ₹3,493 (1.01 cr × 3,493 = ₹3,528 cr; small mismatch).
4. Welspun Living −3.8% on proposed 25% US tariffs, despite targets of ₹15,000 cr revenue and ₹2,000–2,200 cr operating profit by FY29.
5. LG Electronics India −3.4% on a block deal: 1.39 cr shares (2.05%), ₹2,464 cr at ₹1,767.40.
6. Duplicates: NIIT buyback, Rubicon VAI, Sun–Organon (see V1).
B. Rules
- **R1 Earnings-surprise momentum (Siemens Energy).** Long after results when PAT growth is >80% YoY and EBITDA margin expands; hold N days. | swing/positional | NSE cash | 1–20 days | the open after results | NG | NG | PAT YoY >80%, revenue YoY >30% (from the example) | quarterly results, prices | yes | none | medium
- **R2 Block-deal reaction study.** The same event type gave opposite moves: Schaeffler +4.5% (6.5% equity), LG −3.4% (2.05% equity). Test which side drives direction (promoter selling vs strategic buyer, discount to CMP). | other (event) | NSE cash | day 0–5 | NG | NG | NG | buyer/seller identity, deal price vs prior close | NSE block/bulk deal data | yes | none | medium
- **R3 Management FY30 targets → positional long (Jupiter Wagons).** | positional | NSE cash | multi-year | at the open after commentary | NG | FY30 targets | funding internal | guidance tracking | partly | CLAIM: ₹8,000–10,000 cr revenue by FY30 at 16–17% EBITDA | low
- **R4 Tariff headline → textile exporter weakness (Welspun Living −3.8%).** | swing | NSE textiles | days | NG | NG | NG | US tariff 25% proposed | news, prices | partly | none | low
C. Forecasts: Jupiter Wagons ₹8,000–10,000 cr revenue by FY30; Welspun Living ₹15,000 cr revenue and ₹2,000–2,200 cr operating profit by FY29.
D. Comment: R2 is the valuable one, because block deals alone do not set direction; you need the counterparty. Gemini's rules lacked any stop or exit, and its "Rubicon twist" is just a duplicate.

### Video 6: Stronger rupee aids Indian bonds amid fears of larger RBI rate hike | ET Markets (article) | et-136315690
Useful: PARTLY
A. Key points
1. G-secs recovered their opening losses on lower oil and a stronger rupee.
2. 6.94% 2036 benchmark yield 7.2990% at 10:05 IST.
3. Rupee strengthened past 92 to ~91.70/$ on heavy FPI equity buying (rupee rose nearly 3% in November).
4. RBI risk: elevated inflation and 7.9% Jul–Sep GDP → possible 50 bp hike instead of 25.
5. 5-year OIS 6.52%.
B. Rules
- **R1 Oil-down + INR-up bond relief filter.** Hold or buy G-secs when Brent falls and USD/INR breaks below a round level (92) on FPI equity inflows, even in a hiking cycle. | macro | India G-sec | days | NG | NG | NG | Brent ↓ and INR ↑ the same day | Brent, USD/INR, FPI flows, 10Y yield | yes (daily regression) | none | medium
C. Forecasts: the RBI decision (25 vs 50 bp) at the next policy meeting (Dec 2026).
D. Comment: Good macro filter; the levels (7.299%, 91.70, 6.52%) serve as a baseline for V14 and V20. Gemini's entry/exit "not applicable" is fine for a filter.

### Video 7: Will S&P 500 hit 8,000 this year? Here's what Citigroup thinks | CNBC-TV18 market (article) | cnbctv18-20046963
Useful: PARTLY
A. Key points
1. Citi (Scott Chronert): S&P 500 year-end 2027 target 8,300.
2. Drivers: semiconductor resilience; Fed tightening peaks in Q1, easing in H2; AI compute demand; data-centre build-out issues resolving.
3. Semis' earnings growth is gradually deteriorating but already "overly discounted".
4. Street range for 2027: BofA 7,800 (low), Citi 8,300, Morgan Stanley 8,700, Yardeni 9,000 (high).
5. Bajaj Finance FD up to +35 bps (senior citizens up to 8.60%); Hubtown ₹600 cr QIP to retire debt; Waaree Renewable new CEO; IRDAI lets ICICI Pru MF take up to 9.95% of HDFC Life.
B. Rules
- **R1 Citi S&P 500 2027 target as forecast.** | macro | US index | to Dec 2027 | NG | NG | 8,300 | Fed peak Q1, easing H2 | S&P level | yes (forecast) | CLAIM | high
- **R2 QIP for debt retirement → long (Hubtown).** Event study of QIPs whose stated use is debt reduction. | other (event) | NSE cash | NG | NG | NG | NG | QIP size ₹600 cr; QIP price NG | QIP filings, prices | partly | none | low
C. Forecasts: S&P 500 at YE2027 — BofA 7,800 / Citi 8,300 / MS 8,700 / Yardeni 9,000. Fed: peak tightening Q1 2027, easing H2 2027 (Citi).
D. Comment: The title says "8,000 this year" but the body gives 8,300 for YE2027. Gemini's "FD rate" rule is not a trading rule and is dropped. The HDFC Life stake approval is news only.

### Video 8: HAL, SAIL among 10 PSU stocks that saw biggest rise in govt holding in Q2. How many do you own? | ET Markets (article) | et-136358570
Useful: PARTLY
A. Key points (Q2 rise in the value of the government's holding / stock change)
1. HAL +₹13,741 cr (to ₹2,23,645 cr), stock +6.55%.
2. PNB +₹5,130 cr (₹91,060 cr), +5.97%.
3. Oil India +₹2,921 cr (₹41,346 cr), +7.60%.
4. SAIL +₹2,148 cr (₹48,725 cr), +4.61%.
5. Engineers India +₹1,990 cr (₹8,931 cr), +28.67%.
6. BEML +₹1,044 cr (₹8,966 cr), +13.18%.
7. ITDC +₹750 cr (₹5,133 cr), +17.12%.
8. BHEL +₹284 cr (₹84,157 cr), +0.34%.
9. Mishra Dhatu +₹266 cr (₹6,067 cr), +4.59%.
10. RITES "+₹1,58 cr" — a typo; the arithmetic gives ≈₹158 cr (₹7,254 cr), +2.22%.
B. Rules
- **R1 (Gemini rule judged WRONG/circular).** "Track PSUs with the biggest rise in govt holding value as an accumulation signal." The value rise equals the price rise (HAL: 13,741 / 2,09,904 = 6.55%, exactly the stock gain), so it says nothing about accumulation. Replacement: track the change in govt **shareholding %** quarter on quarter; a falling % flags OFS supply (see V34). | investing | NSE PSU | quarterly | NG | NG | NG | govt holding % change | shareholding pattern data | yes | none | medium
C. Forecasts: none.
D. Comment: Classic mistake: an article ranks by mark-to-market value, and the AI turned it into an "accumulation" signal. Only the % holding change is meaningful.

### Video 9: Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates | ET Markets (article) | et-136176736
Useful: YES
A. Key points
1. MCX silver: key support ~₹1,47,000; upside eyeing ₹1,49,000.
2. MCX gold: resistance ~₹1,27,000; support ₹1,21,000.
3. Spot gold resistance $3,630–3,660; spot silver resistance $43.50–44.00.
4. The bounce came from bargain hunting and short covering after a steep 2-session fall into oversold territory.
5. Experts: stagger fresh buying; don't chase rallies.
B. Rules
- **R1 MCX silver support buy.** | swing | MCX silver | days | near ₹1,47,000 | NG (suggest: close < ₹1,47,000) | ₹1,49,000 | after a 2-session fall/oversold | MCX daily/hourly | yes | none | medium
- **R2 MCX gold range trade.** | swing | MCX gold | days–weeks | near ₹1,21,000 | NG | near ₹1,27,000 | range holds | MCX daily | yes | none | medium
- **R3 Spot gold resistance exit.** | swing | spot gold | days | NG | NG | $3,630–3,660 | — | XAU/USD | yes | none | medium
- **R4 Spot silver resistance exit.** | swing | spot silver | days | NG | NG | $43.50–44.00 | — | XAG/USD | yes | none | medium
- **R5 Two-day-drop oversold bounce in precious metals.** Buy after 2 consecutive steep down sessions (size NG). | swing | MCX gold/silver | 1–3 days | after day 2 | NG | NG | "steep" undefined, NG | daily OHLC | yes, once a threshold is set | none | low
C. Forecasts: MCX silver toward ₹1,49,000 (short term, late Nov 2026).
D. Comment: Clean levels. R1's reward of ₹2,000 on ₹1,47,000 is only 1.4%, so it needs a tight stop. Check consistency with V3 (MCX gold ₹1,25,350 on 27 Nov, inside this range).

### Video 10: Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer | CNBC-TV18 market (article) | cnbctv18-20043933
Useful: YES
A. Key points
1. Bosch +8% on the record date for its split + bonus.
2. Godfrey Phillips +6% on a family settlement.
3. Muthoot and Manappuram −3–4% on regulatory scrutiny of gold loans.
4. Zydus +3% on buying Sintetica SA (₹2,070 cr; CHF 190 m EV).
5. GE Power India (Ashish Kyal): ~10x earnings, margins 14%→8%; support ₹510–520, SL ₹510, target ₹720–725.
6. Sanofi India: revenue fell, margin 22%→33%, a year-long decline; key hurdle ₹3,400.
7. Radico Khaitan: mcap ~₹63,000 cr, ~80x P/E, sales +15%, 20% operating margin; "inverted cup-and-handle", target ₹5,300, SL ₹4,470.
8. SBI Card 1% fee on some high-value fuel/transport spends from 1 Dec; RBL reinstates rewards.
9. Goldman: RBI +25 bp on 4 Dec, hawkish.
10. Sugar dealers' stock limit 4,000 quintals; Omaxe RERA (3 Mohali projects); Meesho +6.6% on a board rejig.
11. Copper demand as a proxy for real activity.
12. Premier Explosives guidance: ₹500–600 cr turnover; Q3/Q4 ≈ Q2; exports ₹200–250 cr in FY28; RDX plant water trials by 15 Dec, production by end-Dec.
13. IEX to explore a Mineral Exchange subsidiary; Adani Green PPA at ₹4.94/kWh; Cupid at an ATH; Nifty Realty +2%.
14. Hong Kong: 8 of 10 IPOs ≥$1 bn trade below issue (Zhongji Innolight −39%, Luxshare −21%).
15. CG Power: Citi Buy, target ₹1,100 (~37% above ₹804.25).
B. Rules
- **R1 GE Power support-zone long.** | positional | NSE cash | weeks–months | ₹510–520 | ₹510 | ₹720–725 | — | daily OHLC | yes | none | high
- **R2 Radico long.** | positional | NSE cash | NG | CMP near lifetime high | ₹4,470 | ₹5,300 | pattern label suspect (see D) | daily OHLC | yes | none | medium
- **R3 Sanofi India ₹3,400 breakout trigger.** Long only on a close above ₹3,400. | positional | NSE cash | NG | close > ₹3,400 | NG | NG | margin expansion 22→33% | daily OHLC | yes | none | medium
- **R4 CG Power to Citi target.** | positional | NSE cash | ~12 m | ~₹804 | NG | ₹1,100 | power-equipment cycle | price | partly | CLAIM: 37% upside | medium
- **R5 Gold-loan NBFC regulatory-scrutiny short/avoid.** | swing | NSE NBFC | days | on regulatory news | NG | NG | −3–4% day-0 | news, prices | partly | none | low
- **R6 Mega-IPO avoid (HK).** Avoid ≥$1 bn IPOs after listing; test the share trading below issue at N months for India as well. | investing | HK / India IPOs | 3–12 m | NG | NG | NG | issue size ≥$1 bn | IPO database | yes | CLAIM: 8/10 below issue | high
- **R7 Split/bonus record-date run-up.** | other (event) | NSE cash | announcement → record date | on the announcement | NG | before the record date | — | corporate actions | yes | none | medium
C. Forecasts: RBI +25 bp on 4 Dec 2026 (Goldman); Premier Explosives RDX production by end-Dec 2026, FY28 exports ₹200–250 cr; CG Power ₹1,100.
D. Comment: In R1 the stop sits at the bottom of the entry zone (0–2% risk) against ~40% reward, so it will be stopped often: test the hit rate. In R2, an inverted cup-and-handle is a BEARISH pattern, so the label conflicts with a long target; it is probably a mis-label for cup-and-handle (verify).

### Video 11: Nvidia loses $330 billion in market value after report on delayed 10-Q filing | CNBC-TV18 market (article) | cnbctv18-20048698
Useful: PARTLY
A. Key points
1. Nvidia −8% on Fri 4 Dec on a report of a delayed 10-Q; about $330 bn of value lost.
2. Nasdaq 100 −2.5%, S&P −1.2% by 10:30 NY. Micron/Broadcom −5%, AMD −7%, SOXX −5%, CoreWeave −9%.
3. US 10Y slipped to 5.00% after payrolls fell by 6,000 (expected +86,000); unemployment 4.0% vs 4.1% expected.
4. Bloomberg survey: Fed +25 bp in December, another hike in March. Consumer sentiment at a 10-month high.
B. Rules
- **R1 Filing-delay shock → avoid/short sector peers on day 0.** | intraday/swing | US semis (read-through to Indian IT/semis) | 1–3 days | short on the gap-down | NG (Gemini's "above prior-day high" is NOT in the source) | NG | delayed SEC filing headline | news timestamps, intraday prices | partly (few events) | none | low
C. Forecasts: Fed +25 bp Dec 2026 and +25 bp Mar 2027 (Bloomberg survey).
D. Comment: Rare event with a small sample. Gemini invented the stop and exit. Note the odd mix: negative payrolls and a hike still expected.

### Video 12: Nifty IT index flags breakout from 3 important chart patterns; details here | Business Standard markets (article) | bs-126112700177
Useful: YES
A. Key points
1. Three signals: a descending-trendline breakout, an inverted head-and-shoulders, and a golden cross (50-DMA above 200-DMA).
2. PL Capital: testing trendline resistance at 33,000–33,300; RSI 63.42; relative strength vs Nifty 50 improving.
3. PL: a decisive weekly close above the trendline on higher volume → targets 35,500, then 38,000–39,000; key support 30,100–30,600.
4. Emkay: the inverse H&S formed near the lower band of a 5-year range, after a 40% correction and 40 weeks of consolidation.
5. Nifty IT / Nifty 200 ratio rebounding from multi-year support held since 2012.
6. Emkay strategy: accumulate 31,700–32,900, SL 30,400, target 39,000.
B. Rules
- **R1 Emkay Nifty IT accumulation.** | positional | Nifty IT (index/ETF) | months | 31,700–32,900 | 30,400 | 39,000 | inverse H&S + golden cross | index daily/weekly | yes | none | high
- **R2 PL weekly-close trendline breakout.** Long on a weekly close above 33,300 with volume above the prior week's. | positional | Nifty IT | weeks–months | weekly close > 33,300 | weekly close < 30,100 (support zone) | 35,500, then 38,000–39,000 | RSI ~63; RS vs Nifty rising | weekly OHLCV | yes | none | high
- **R3 Sector ratio multi-year support filter.** Overweight a sector when its ratio to Nifty 200 rebounds from a multi-year (since 2012) support. | positional | NSE sector indices | months | ratio bounce | NG | NG | ratio support held | sector/Nifty200 ratio history | yes | none | medium
C. Forecasts: Nifty IT 35,500 / 38,000–39,000 (PL); 39,000 (Emkay), horizon NG (positional).
D. Comment: Best-quantified item in the packet. Risk in R1: from the 32,300 midpoint, risk ~1,900 vs reward ~6,700 (1:3.5). Cross-check with V19: Nifty IT fell to 32,765 on 1 Dec, inside Emkay's zone.

### Video 13: Kospi gains, Nikkei slips; Asian markets mixed as AI stocks rebound | CNBC-TV18 market (article) | cnbctv18-20044902
Useful: PARTLY
A. Key points
1. MSCI Asia Pacific +0.4%; Kospi +0.62%, TAIEX +0.15% as the AI-stock recovery extends.
2. South Korea November exports +95.9% YoY (working-day adjusted), $121.6 bn, on semis. Unusually large; verify.
3. Japan large-firm capex ex-software +2.2% QoQ in Q3, above expectations.
4. Morgan Stanley (Mike Wilson): the next bull-market leg is starting; add cyclicals and AI names (Broadcom, Alphabet); S&P 500 8,700 by end-2027.
5. Rubicon got USFDA clearance for Pithampur (2027 ramp-up); NTPC Green 6.3 MW wind COD in Gujarat.
B. Rules
- **R1 Korea exports as an AI/semis lead indicator.** Overweight Asian semis/AI when Korea's monthly export growth is strongly positive (threshold NG). | macro | Asia/US semis | monthly | after the 1st-of-month Korea trade data | NG | NG | threshold NG | Korea MOTIE export data, SOX | yes | none | medium
- **R2 MS add-cyclicals call.** | macro | US equities | to end-2027 | NG | NG | S&P 8,700 | — | index | yes (forecast) | CLAIM | medium
C. Forecasts: S&P 500 8,700 by end-2027 (Morgan Stanley); Rubicon Pithampur commercial ramp-up in 2027.
D. Comment: +95.9% YoY exports is extreme; confirm it isn't a base effect or a typo. Gemini's "buy the selloff" rule had no numbers.

### Video 14: India rate swaps signal traders see end to RBI's hiking cycle | ET Markets (article) | et-136714051
Useful: YES
A. Key points
1. After a 50 bp RBI hike, swaps price a pause or end to the cycle.
2. The 2s10s swap spread is near inversion; the 1s5s spread is already negative → easing expected later.
3. The 10Y G-sec fell 16 bp to 7.23% from a one-month high after the policy.
4. Falling oil plus RBI credibility cap long rates.
B. Rules
- **R1 Post-peak-hike duration buy.** Buy long-dated G-secs when the 1s5s OIS spread turns negative after a hike and the 10Y is falling from a 1-month high. | macro | India G-sec / gilt funds | weeks–months | 1s5s < 0 after a hike | NG | when the curve re-steepens via higher short rates (NG) | Brent falling | OIS curve, 10Y yield | yes | none | medium
C. Forecasts: market-implied end of the RBI hiking cycle after the Dec 2026 50 bp hike.
D. Comment: Combine with V6/V20: the 10Y went 7.30% → 7.23%. Note: V16 still expected a 50 bp hike, so the sequence is consistent.

### Video 15: Back with a bang! After 14% fall in a year, Redtape shares jump 7% defying Sensex, Nifty crash - Rally reason explained | LiveMint markets (article) | livemint-11796205817463
Useful: PARTLY
A. Key points
1. 2 Dec: open ₹104.40, high ₹121.70, close ₹112.29. NOTE: open to high is +16.6%, not 7%; open to close is +7.6%. The "7%" is likely close vs previous close.
2. Volume ~213.77 lakh shares on NSE.
3. Q2 FY27: revenue −3.68% to ₹474.30 cr; PAT +29.27% to ₹35.60 cr; NPM 7.5% (from 5.6%); EBITDA +8.2% to ₹89 cr; EBITDA margin 18.9% (from 16.8%).
4. 52-week high ₹158.99 (27 May); low ₹101 (4 Nov).
B. Rules
- **R1 52-week-low high-volume reversal + margin expansion (rewritten).** Long when price is within 5% of its 52-week low (5% is my assumption; source NG), the day's volume is ≥3x its 20-day average (multiple NG), and the latest quarter shows YoY margin expansion despite falling revenue. | swing/positional | NSE small/mid | weeks | close of the volume day | below the 52-week low (₹101) | 52-week high ₹158.99 or a trailing stop | broad market down that day (relative strength) | OHLCV, quarterly results | yes | none | medium
C. Forecasts: none.
D. Comment: Gemini set thresholds equal to this one stock's numbers (NPM ≥7.5%, EBITDA ≥18.9%), which overfits; use "margin expanded YoY". Fix the 7% vs 16.6% wording.

### Video 16: Why Ankit Jain sees opportunities in Indian equities despite the rally | Explained | CNBC-TV18 market (article) | cnbctv18-20046532
Useful: YES
A. Key points
1. November: large caps +13%; mid/small +8–10%, after a 25–30% correction from the Sept 2024 peak.
2. Large caps trade ~19x 1-year-forward earnings vs a 10-year average of 20–20.5x; they were 16x a month earlier.
3. Private banks: ~1 SD below their historical valuation, P/B ~2x, credit growth expected in the high teens.
4. Exporters (chemicals, textiles, auto ancillaries, machinery, industrial consumables, CRO/CDMO) helped by ~15% relative currency depreciation over a year plus FTAs (UK signed; EU/US possible).
5. Near-term volatility around RBI: a 50 bp hike expected; sticky food inflation pushing CPI "slightly above the 4–6% band".
B. Rules
- **R1 Large-cap forward P/E band (corrected).** Buy the Nifty when its 1-year-forward P/E is ≤16x; reduce at 20–20.5x (10-year average). Gemini wrote "historical 19–19.5x", which is WRONG: 19x is the current level, 20–20.5x is the average. | investing | Nifty 50 | months–years | fwd P/E ≤16x | NG | fwd P/E ≥20x | — | consensus forward EPS history | yes | none | high
- **R2 Private bank value zone.** Buy a private-bank basket when aggregate valuation is ≥1 SD below its long-run mean, P/B ≈2x, and credit growth is ≥15% (high teens). | investing | NSE private banks | 1–3 y | the conditions above | NG | mean reversion to average P/B | — | P/B history, credit growth | yes | none | medium
- **R3 Currency-depreciation exporter tilt.** Overweight export manufacturers after ~15% REER/relative depreciation over 12 m, plus an FTA pipeline. | investing | NSE exporters | 1–3 y | depreciation ≥15% (relative) | NG | NG | FTA progress | REER, sector returns | yes | none | medium
- **R4 Pre-RBI hawkish de-risk.** Trim beta before an RBI meeting where a 50 bp hike is expected and CPI is above 6%. | macro | Nifty | event window | before the meeting | NG | after the policy | CPI > upper band | CPI, policy dates | yes | none | medium
C. Forecasts: continued opportunity in Indian equities (no horizon); 50 bp RBI hike (Dec 2026).
D. Comment: Strong framework. Correct "4–6% band": the RBI tolerance band is 2–6% with a 4% target. The jump from 16x to 19x in one month was mostly price (+13%) plus the forward roll.

### Video 17: Gold steady, heads for weekly gain as markets await Fed signals | ET Markets (article) | et-136206965
Useful: YES
A. Key points
1. Spot gold $3,567.33; US Dec futures $3,565.20 (+0.8%).
2. A Fed hike is expected in December; CME FedWatch prices a 66% chance of a 50 bp hike in January.
3. HSBC: continued equity weakness risks spot gold breaking key support at $3,400.
4. China's net gold imports via Hong Kong rose 1.6% MoM in October, the highest since April.
5. BoJ's Tamura: faster hikes if inflation overshoots; a December hike is possible.
6. Silver −4.3% to $41.51; platinum +0.6% to $1,292.47; palladium −0.5% to $868.53.
B. Rules
- **R1 Gold $3,400 breakdown.** Exit longs / go short on a daily close below $3,400 while equities are weak and hikes are priced. | swing | spot gold / COMEX | days–weeks | daily close < $3,400 | NG | re-enter long on a close back above $3,400 | equity weakness; Fed hike odds high | XAU daily, S&P, FedWatch | yes | none | high
- **R2 China HK import demand floor.** Keep a bullish bias when China's net imports via HK rise MoM to a multi-month high. | macro | gold | monthly | after the HK data release | NG | NG | MoM > 0 and at a ≥6-month high | HK C&SD data | yes | none | medium
C. Forecasts: HSBC: risk of gold breaking $3,400 (near term); Fed Dec 2026 hike; 66% odds of +50 bp in Jan 2027.
D. Comment: The $3,400 level is clean. Gemini's stops ("recent swing high") are its own additions, not from the source.

### Video 18: Dollar hovers near 20-month high ahead of US labour data | ET Markets (article) | et-136311305
Useful: PARTLY
A. Key points
1. DXY ~104.45–104.59, a 20-month high, on bets of tighter Fed policy.
2. USD/JPY near 160 ahead of the BoJ; a hike and hawkish Ueda expected.
3. US 2Y 4.761%.
B. Rules
- **R1 DXY multi-month-high momentum.** Long USD (or underweight INR assets) while DXY > 104.5 at a 20-month high ahead of US data/Fed meetings. | macro | FX | days–weeks | DXY > 104.50 | NG | NG | hike expectations rising | DXY, 2Y yield | yes | none | medium
- **R2 USD/JPY 160 intervention zone.** Avoid long USD/JPY near 160 into a BoJ meeting. | macro | FX | days | ≥159.5 (approx.) | NG | after the BoJ/intervention | BoJ meeting within days | USD/JPY, BoJ calendar | yes | none | medium
C. Forecasts: BoJ hike at the Dec 2026 meeting (expected).
D. Comment: Gemini wrote "transcript galat ho sakti hai" on an article, which doesn't apply. Relevance for India: a strong DXY pressures INR and FPI flows (contrast with V6, where INR strengthened).

### Video 19: Nifty IT falls 2% as rupee, AI rally weigh on sentiment; TechM top loser | Business Standard markets (article) | bs-126120100253
Useful: YES
A. Key points
1. Nifty IT −2% to 32,765 on 1 Dec 2026 (stronger INR; global AI rally pulling flows away).
2. Each 1% INR appreciation vs USD cuts IT operating margin by 30–60 bp (depending on hedging).
3. US clients cautious on discretionary spend → slower revenue conversion despite healthy pipelines.
4. Indigo Paints +8% as its board considers a first-ever buyback on 4 Dec 2026.
B. Rules
- **R1 INR appreciation IT margin filter.** Underweight IT exporters when USD/INR falls ≥1% over a month (threshold my assumption; sensitivity 30–60 bp per 1%). | positional | NSE IT | monthly–quarterly | INR ↑ ≥1% | NG | NG | hedge book | USD/INR, IT margins | yes | CLAIM: 30–60 bp per 1% | high
- **R2 First-ever buyback board meeting run-up.** Long from the announcement to the board-meeting date. | other (event) | NSE cash | announcement → meeting | on the announcement | NG | at/before the meeting date | must be the company's first-ever buyback | corporate announcements | yes | none | medium
C. Forecasts: none (Indigo buyback board meeting on 4 Dec 2026).
D. Comment: Gemini framed R2 as a "paint sector" rule, which is wrong; it is a buyback event rule for any sector. Nifty IT at 32,765 sits inside Emkay's 31,700–32,900 accumulation zone (V12).

### Video 20: Indian bonds inch up in thin trade ahead of RBI meet | ET Markets (article) | et-136331785
Useful: YES
A. Key points
1. 6.94% 2036 yield settled at 7.2884% (−1.5 bp), in thin trade.
2. The 10Y struggled to sustain above 7.30%; buyers emerged there.
3. Banking-system liquidity moved into surplus.
4. OIS: 1Y 6.59%, 2Y 6.50%, 5Y 6.52% (flat-to-inverted).
B. Rules
- **R1 10Y 7.30% cap → buy duration.** Buy G-secs/gilt funds when the 10Y tests 7.30% and fails to close above it, with system liquidity in surplus. | macro | India G-sec | days–weeks | 10Y ≥7.28% with no close >7.30% | daily close >7.32% (my suggestion; NG) | yield falls to 7.20–7.23% (from V14) | liquidity surplus | 10Y daily, RBI liquidity data | yes | none | medium
C. Forecasts: none.
D. Comment: V14 later shows the 10Y at 7.23%, so this rule worked once. Thin trade weakens any signal from a single day.

### Video 21: CCL Products raises FY27 volume growth guidance to 15-20%, sees momentum continuing | CNBC-TV18 market (article) | cnbctv18-20045171
Useful: PARTLY
A. Key points
1. FY27 volume-growth guidance raised to 15–20% (from 10–15%) on lower coffee prices and early bookings.
2. EBITDA/kg stable in FY27; ~5% growth next year (mix, small packs).
3. Freeze-dried capacity is complete, with full utilisation expected; no new capex for now.
4. Domestic branded: ₹550 cr this year; ₹1,000 cr sooner than planned; a separate listing is being evaluated.
B. Rules
- **R1 Guidance-upgrade long.** Long when a company raises its volume-growth guidance mid-year (here +5 pp on both ends). | positional | NSE cash | months | after the announcement | NG | NG | input-cost tailwind | guidance history, prices | yes (event study) | none | medium
C. Forecasts: CCL FY27 volume +15–20%; FY28 EBITDA/kg +~5%; domestic branded revenue ₹550 cr in FY27.
D. Comment: The guidance-raise event is testable. The separate listing of the branded business is a possible re-rating trigger (no date given).

### Video 22: Paras Defence shares jump 14% after Airbus partnership sends stock to 52-week high | CNBC-TV18 market (article) | cnbctv18-20048041
Useful: PARTLY
A. Key points
1. Paras Defence +14% to a 52-week high after Airbus chose it as its primary industrial partner for UAS.
2. Platforms: U030 Flexrotor, Capa X, Aliaca, VSR700, U145. Paras becomes prime contractor for MoD/MHA tenders.
3. A U030 demo unit will be stationed in India for evaluations.
B. Rules
- **R1 Global OEM partnership + 52-week-high breakout.** Long on the first pullback after a ≥10% gap/rally to a 52-week high on an OEM partnership. | positional | NSE defence | weeks | pullback (size NG) | recent swing low (NG) | NG | news + 52-week high | OHLC, news | partly | none | low
C. Forecasts: none (MoD/MHA tenders, timing NG).
D. Comment: V34 gives levels for the same stock: buy ~1,548, SL 1,500, target 1,620. Use those instead of Gemini's undefined entry.

### Video 23: Snowflake stock jumps 8% after Q3 revenue beat: 8 key things to know | ET Markets (article) | et-136403240
Useful: NO — single US-stock earnings recap (revenue $1.74 bn +43%, NRR 129%, product-revenue guide $6.232 bn) with no trading rule and no Indian link. Gemini also judged it not useful.

### Video 24: HFCL shares in 5% upper circuit after board approves demerger of EPC, system integration business | CNBC-TV18 market (article) | cnbctv18-20051817
Useful: YES
A. Key points
1. The board approved demerging EPC & System Integration into HFCL Connectivity Systems (HCSL). Ratio: 1 HCSL share per 10 HFCL shares.
2. The demerged unit is loss-making: EBIT loss ₹113 cr in FY26, widening to ₹210 cr in H1 FY27; working-capital heavy (unbilled receivables).
3. Retained HFCL (OFC, cables, telecom gear, defence, AI/DC connectivity) targets: >₹10,000 cr revenue, 25–27% EBITDA margin, ROCE >25%. Capex ₹700 cr FY27, ~₹1,200 cr FY28.
4. HCSL FY28 target: >₹1,500 cr revenue at 8–10% EBITDA margin.
5. HFCL is in Long-Term ASM Stage 3: 100% upfront margin, no intraday leverage, no reduced-collateral benefit, 5% band. The stock hit a 5% upper circuit.
6. Duplicates: NIIT buyback, Rubicon VAI, Sun–Organon.
B. Rules
- **R1 Demerger of a loss-making unit → parent re-rating.** Long the parent on a demerger approval when the spun-off unit is loss-making (EBIT < 0) and working-capital heavy. | positional | NSE cash | announcement → listing | the day after the announcement | NG | at listing of the demerged entity | entitlement ratio known (1:10) | segment EBIT, record date | yes (event study) | none | medium
- **R2 ASM Stage 3 filter.** Exclude stocks in LT-ASM Stage 3 from intraday/leveraged strategies (100% margin, 5% band). Note: a 5% band means upper/lower circuits cap moves and fills are uncertain. | other (risk filter) | NSE | all | — | — | — | ASM list membership | NSE ASM lists | yes | none | high
C. Forecasts: HFCL retained business >₹10,000 cr revenue at 25–27% EBITDA, ROCE >25% (horizon not stated; likely FY28); HCSL FY28 >₹1,500 cr revenue at 8–10% margin; capex ₹700 cr FY27 / ₹1,200 cr FY28.
D. Comment: Good fundamental event. Watch the 5% band: the upper circuit means the stock may be untradeable on news days, which bias backtests.

### Video 25: US stock market today: Dow Jones jumps 510 points, S&P 500 rises 1.2%, Nasdaq gains 1.7% | CNBC-TV18 market (article) | cnbctv18-20043416
Useful: PARTLY
A. Key points
1. Dow +510, S&P +1.2%, Nasdaq +1.7%; weekly gains led by tech despite rate-hike jitters.
2. Meta and Amazon ~+3%, Broadcom +2%; "Anthropic advanced >8%": Anthropic is not a listed stock as far as I know, so this is likely an error. Verify.
3. "Nvidia +31% on Monday after CEO reinstatement": extraordinary; verify against the source.
4. PCE data reinforced expectations of multiple Fed hikes.
5. Copper extended its recovery; oil heading for its first weekly gain of the month on Middle East infrastructure risk.
6. China stocks had their best session in more than 2 years after a rare midday official support statement.
7. Duplicates: Rubicon Pithampur, NTPC Green 6.3 MW, Bajaj Finance FD.
B. Rules
- **R1 Rare midday official-support statement → China long.** | intraday/swing | China indices / HK ETFs | 1–5 days | right after the statement | NG | NG | statement unscheduled, midday | news timestamps, CSI 300 intraday | partly (rare events) | none | low
- **R2 PCE-driven hike cycle → underweight high-valuation tech.** | macro | US tech | weeks | after a hot PCE print | NG | NG | PCE above consensus | PCE surprises, NDX | yes | none | low
- **R3 Middle East energy-infrastructure attack → long crude.** | swing | Brent/WTI, MCX crude | days | on a confirmed attack | NG | when supply routes stabilise | — | news, crude prices | partly | none | low
C. Forecasts: none.
D. Comment: Two suspect facts (Anthropic, Nvidia +31%) reduce trust in this article or summary. The rules are narrative; none has numbers.

### Video 26: Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal | CNBC Awaaz. | frGfi_fwN5g
Useful: YES
A. Key points
1. BHEL 420 CE @ ₹11.40: buy; SL ₹8; target ₹18. Call writers on the 420 strike are covering heavily (sector momentum).
2. BDL: a price-and-volume breakout, retested its neckline, then reversed up. Futures ~1,180; 1,180 CE (ATM) ~₹42: buy above ₹40; SL ₹32; next target ₹70–80.
3. Maruti 13,900 CE: buy; SL ₹200; T1 ₹270; T2 ₹310 (entry premium NG).
B. Rules
- **R1 Call-writer unwinding → buy that strike's CE.** Buy a stock call when OI at that strike falls sharply (writers covering) as price rises. | options | NSE stock options | intraday–2 days | BHEL 420 CE ~₹11.40 | ₹8 (−30%) | ₹18 (+58%) | strike OI falling with price up; sector momentum | strike-wise OI (intraday), option prices | yes | none | high
- **R2 Neckline-retest breakout → ATM CE.** After a price+volume breakout, wait for the neckline retest to hold, then buy the ATM call. | options | NSE stock options | intraday–swing | BDL 1,180 CE above ₹40 | ₹32 (−20%) | ₹70–80 (+75–100%) | breakout volume > average (multiple NG) | OHLCV, option chain | yes | none | high
- **R3 Maruti 13,900 CE.** | options | NSE stock options | intraday–swing | NG | ₹200 | ₹270 / ₹310 | — | option prices | partly (entry missing) | none | medium
C. Forecasts: none.
D. Comment: Typical premium SL is −20% to −30% with targets of +55% to +100%, which can be standardised and backtested. Expiry is not stated for any trade; assume the current month.

### Video 27: Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business | Evening Investors | hrzmk9Cz24Q
Useful: YES
A. Key points
1. Indian indices track crude: when crude falls, indices rise, and vice versa.
2. "Kospi" bubble fell from 1,500 to 1,030; the next phase could reach 1,650–1,700, a ~35% spike (the levels don't match the Kospi's actual range; tmbw).
3. Nikkei: the bubble burst, then a flag pattern; target 80,000.
4. No index worldwide currently looks worth shorting.
5. Nifty map: up to 24,800 this round, then back to 23,800, then possibly toward 26,000.
6. Bank Nifty map: 60,000 → back to 56,000 → then toward "620,000" (tmbw; likely 62,000).
7. Private banks: Axis toward 1,500 (momentum); Kotak 12–13% move possible but an unexciting chart; IndusInd "underbought", the third-best private bank; AU Bank +20% to a new high possible; ICICI chart doubtful; HDFC Bank +7–8% in line with the Nifty.
8. "The real cream is outside the index": Bandhan to perform like RBL (call from ₹150 flaring up); hold PSU banks such as Bank of India and UCO ("यूओबी", tmbw).
9. KFin Technologies (weekly chart): sideways consolidation after a one-way 2023 bull run. It may revisit ₹800; above ₹1,000 a ₹5,000 call triggers, with a 3–4 year horizon (analogy: BSE 400 → 1,200 → 2,400 → 3,200). "For investors, not traders."
10. Zensar: AI-revolution beneficiary; an internal "three-bagger" call for about the last month (~20 days).
11. L&T fell on Middle East exposure (Iran retaliation). "Above 3,850, play for 4,600"; after 4,600 a substantial correction is possible (stock implied to be L&T; tmbw).
12. ABB could double in the next 6 months; Siemens ("सीमेंट्स", tmbw) +40%.
13. BHEL: extremely overbought, moving sideways; may dip to 370–375; if 370 breaks… (cut).
B. Rules
- **R1 Crude–index inverse filter.** Bias Nifty long on days when Brent falls ≥2% (threshold NG). | macro/intraday | Nifty | daily | NG | NG | NG | — | Brent, Nifty daily returns | yes | none | medium
- **R2 Nifty path map.** 24,800 → 23,800 → 26,000. Sell near 24,800; buy near 23,800. | positional | Nifty | weeks–months | sell ~24,800 / buy ~23,800 | NG | 23,800 / 26,000 | sequence-dependent | Nifty daily | yes (path forecast) | CLAIM | medium
- **R3 Bank Nifty path map.** 60,000 → 56,000 → 62,000 (tmbw). | positional | Bank Nifty | weeks–months | sell ~60,000 / buy ~56,000 | NG | 56,000 / 62,000 | — | Bank Nifty daily | yes | CLAIM | medium
- **R4 KFin breakout investment.** Buy on a weekly close above ₹1,000 (accumulate down to ~₹800). | investing | NSE cash | 3–4 years | weekly close > ₹1,000 (dips toward ₹800 acceptable) | NG | ₹5,000 (revisable) | consolidation after the 2023 run | weekly OHLC | yes | CLAIM: 5x | medium
- **R5 L&T (tmbw) above 3,850.** | positional | NSE cash | NG | above 3,850 | NG | 4,600 | Middle East calming / crude turning | daily OHLC | yes | none | medium
- **R6 Outside-index bank tilt.** Prefer non-index private/PSU banks (Bandhan, BoI, UCO) over index heavyweights. | positional | NSE banks | months | NG | NG | NG | — | returns vs Bank Nifty | yes | CLAIM | low
C. Forecasts (late Nov/Dec 2026, no dates): Nifty 24,800 → 23,800 → 26,000; Bank Nifty 60,000 → 56,000 → 62,000; Nikkei 80,000; Axis 1,500; AU Bank +20%; HDFC Bank +7–8%; Kotak +12–13%; KFin ₹5,000 over 3–4 years; ABB 2x in 6 m; Siemens +40%; BHEL 370–375 dip.
D. Comment: Lots of specific forecasts worth scoring. The Kospi numbers (1,500/1,030) cannot be the Kospi index; probably a caption error or another instrument. Path maps are hard to backtest but easy to score forward.

### Video 28: FIIs & DIIs Bought, So Who Sold? Anil Singhvi on Crude Fall and Market Liquidity Crisis | Zee Business | ihBIiUqkRHA
Useful: PARTLY
A. Key points
1. Crude should fall 3% (on US–Iran developments). Per US Central Command, Hormuz oil shipments hit a record high the previous day.
2. FIIs bought ~₹5,000 cr in cash for the 2nd straight day; index + stock futures ~₹1,260 cr.
3. FII index-futures long position rose to 26%.
4. DIIs (local funds) bought ~₹4,000 cr.
5. MF equity inflow fell from ~₹33,000 cr to ₹6,900–7,000 cr. SIPs are steady, but investors redeemed (profit booking, especially from large-cap funds) after the rally.
B. Rules
- **R1 FII index-futures long-ratio sentiment gauge.** Track FII long % in index futures; a rise from low levels (26%) alongside cash buying on 2+ days = early short covering → bullish bias. | positional | Nifty | days–weeks | long % rising from <30% (threshold my assumption) and 2 consecutive days of FII cash buying ≥₹5,000 cr | NG | when long % >60–70% (NG) | — | NSE participant-wise OI | yes | none | medium
- **R2 MF net-equity-inflow collapse = retail profit-taking signal.** | macro | Nifty | monthly | NG | NG | NG | net inflow drop ~80% MoM | AMFI monthly data | yes | none | low
C. Forecasts: crude −3% (near term).
D. Comment: The 26% long ratio is the most useful number: a historically low level is a contrarian setup. Little else in this filtered transcript.

### Video 29: Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks | CNBC Awaaz. | jGHt235YGiI
Useful: YES
A. Key points
1. Day themes: gold financiers (Muthoot, Manappuram) −3%; Zinc −3%; IT −1%; jewellers (Kalyan, Sky Gold) −4%+; MCX gold −₹2,200; healthcare strong (Apollo at a lifetime high, Narayana at a 52-week high).
2. Nifty intraday: the first candle wiped out the GIFT Nifty low, then 1 red and 7 big green candles; capped at 25,750 (high 25,754).
3. Auto contribution: M&M 84 pts, Tata Motors (tmbw "Ah Motors") 37, Maruti 28.
4. Lupin (~2,100): positional target "220" (tmbw; likely 2,200), SL 2,060; corrected to a retracement support; pharma index strong.
5. TVS Motor (~4,365): targets 4,550/4,575; SL 4,275. A 2-week correction after a rally, support at the 50-day SMA, reversal forming.
6. Apollo Tyres: breakout with auto strength; target 475; SL NG.
7. Unnamed stock: target 215, SL 190.
8. Godrej Consumer "93 94" (tmbw; ~930–940?): SL 890, target 935; reversal signs. The levels look inconsistent if CMP is 930–940.
9. NTPC (~320): bullish candle; SL 313, target 334.
10. Eicher ("Ish Motors", tmbw): higher tops/higher bottoms, fresh breakout; SL 8,275, target 8,575 (cash).
11. City Union Bank SELL: broke an important support, lower tops/lower bottoms; SL 210; target "1995" (tmbw; likely 199.5).
12. Gurmeet Chadha: defence basket of 4–5 stocks, ~15% of the portfolio. Solar Industries' anti-drone system senses at 5 km and fires 60–70 micro-rockets in 40–50 s, vehicle-mounted; its chemical/explosives business is still ~70% (recurring cash). Buy innovative, IP-driven defence names when out of favour (Zen Tech was at "11100", tmbw ~1,100).
13. Export theme (overweight): ~9% of Europe's chemical capacity is offline; China dropped chemicals as a priority sector for the first time in ~20 years; CNY appreciated "2025%" (tmbw); geopolitical issues in Bangladesh. Textiles and chemicals are under-owned.
14. Quick commerce: the market is ~$1 tn in 4–5 years; 4–5% margins → profit pool "506 billion $" (tmbw; arithmetically ~$40–50 bn). Food delivery ₹10,000 cr (last quarter; metric NG). Swiggy ₹241, +4.5%.
B. Rules
- **R1 50-DMA pullback reversal (TVS).** After a rally, buy a ~2-week correction that holds the 50-day SMA with a reversal candle. | swing/positional | NSE cash | 2–6 weeks | ~4,365 | 4,275 (−2.1%) | 4,550/4,575 (+4.2–4.8%) | prior rally; 2-week pullback | daily OHLC, 50-SMA | yes | none | high
- **R2 Retracement-support pharma long (Lupin).** | positional | NSE cash | weeks | ~2,100 | 2,060 | 2,200 (tmbw) | pharma index outperforming | daily OHLC, Fibonacci levels | yes | none | medium
- **R3 HH-HL fresh breakout (Eicher).** | swing | NSE cash | NG | NG (the breakout day) | 8,275 | 8,575 | higher highs/higher lows | daily OHLC | partly | none | medium
- **R4 Support-break short (City Union Bank).** Short when a stock in a LH-LL trend breaks key support. | swing | NSE cash/futures | NG | on the support break | 210 | 199.5 (tmbw) | LH-LL trend | daily OHLC | yes | none | medium
- **R5 NTPC bullish candle.** | intraday/swing | NSE cash | 1–5 days | ~320 | 313 | 334 | bullish candle | daily OHLC | yes | none | medium
- **R6 Godrej Consumer reversal.** | swing | NSE cash | NG | "93 94" (tmbw) | 890 | 935 | reversal signs | daily | partly (prices unclear) | none | low
- **R7 Unnamed stock: SL 190, target 215.** | swing | NSE cash | NG | NG | 190 | 215 | — | — | no (stock unknown) | none | low
- **R8 Apollo Tyres breakout.** | swing | NSE cash | NG | breakout | NG | 475 | auto sector strength | daily | partly | none | low
- **R9 Out-of-favour IP-driven defence accumulation.** | investing | NSE defence | 1–3 y | when the stock is out of favour (drawdown size NG) | NG | NG | technology/IP-led, good balance sheet | price drawdowns, order flow | partly | none | low
- **R10 Export (chemicals/textiles) overweight.** | investing | NSE chemicals/textiles | 1–3 y | NG | NG | NG | EU capacity offline ~9%, China de-prioritised | sector data | partly | CLAIM | low
- **R11 Nifty 25,750 resistance.** Avoid fresh longs below 25,750 after a 200-pt recovery stalls there. | intraday | Nifty | intraday | NG | NG | NG | high 25,754 | intraday OHLC | yes | none | medium
C. Forecasts: quick-commerce market ~$1 tn in 4–5 years (claim); export theme outperformance (no horizon); Lupin 2,200, TVS 4,550–4,575, NTPC 334, Eicher 8,575, City Union Bank 199.5.
D. Comment: Good batch of SMA-pullback trades with clear SL and targets (typical risk ~2%, reward ~4–5%). Several numbers are clearly caption errors (220, 1995, 11100, 2025%, 506 bn); flagged.

### Video 30: Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | kcC1pIlZcBc
Useful: PARTLY
A. Key points
1. Context: US to continue technical talks with Iran; GIFT Nifty +113; crude 78–79 → ~$76. (The references to TCS Q1 results and the 8 July high suggest a July 2026 episode, not December; check the date.)
2. Apollo Micro Systems to buy 41.33% of Premier Explosives, triggering a SEBI open offer → full defence value chain. Green.
3. Dixon–Vivo JV: ~2.2 cr units flow into the JV; potential revenue upgrade ~24% for FY27 and ~40% for FY28. A likely reversal after the fall.
4. IT result (TCS implied): constant-currency growth +0.4% QoQ vs estimates (number garbled, "1.2%"/"max 0.4%"; tmbw). Margin contraction expected (wage hikes). Q4 order book $12 bn. An $800 m deal with SKF (tmbw). Annualised AI revenue +13.5% QoQ. Medium-term margin band 26–28%.
5. M&M: sales volume +32.2%, production +30%; price hikes passed on. Green.
6. Solar Industries: +43% in a year, −3.5% the previous day, expensive. Red, on the Premier Explosives deal impact.
7. Anand Rathi Wealth: AUM +21%, PBT +24%, PAT +24%, revenue +18%. Green → also watch Nuvama Wealth (repeated ATHs).
8. Concor–GAIL: 15-year partnership for LNG dispensing stations (Khodiyar ICD, Ahmedabad). Green.
9. Unnamed ("XID Industries", tmbw): JP Morgan Overweight, target 485 vs CMP 425; tends to make big moves, often an F&O top gainer.
10. Urban Company: accumulation on dips, at the midpoint of its range. Havells entering battery energy storage with a marquee partner. Muthoot Microfin AUM +18% YoY, collection efficiency 93% → ~98%.
11. PepsiCo: India a major volume driver; 7% organic revenue growth.
12. Nifty: the previous day's low was above 23,805 and its high of 24,134 was below the 8 July high → an inside day. "Confidence returns only on a close at the day high."
B. Rules
- **R1 Inside-day breakout (Nifty).** Trade the break of an inside day's range (high 24,134 / low ~23,805 in the example). | swing | Nifty | 1–3 days | above the inside-day high / below its low | the opposite side of the range | NG | — | daily OHLC | yes | none | medium
- **R2 Close-at-day-high confirmation.** Hold Nifty longs overnight only if the close is within X% of the day high (X NG). | intraday→overnight | Nifty | overnight | at the close | NG | next day | X NG | intraday OHLC | yes, once X is set | none | medium
- **R3 Acquirer of a strategic target (value-chain completion) → long acquirer, short competitor.** Apollo Micro long / Solar Industries red. | other (event) | NSE defence | days | after the deal news | NG | NG | stake ≥26% → open offer | deal news, prices | partly | none | low
- **R4 Brokerage target upgrade (JPM 485 vs 425).** | positional | NSE cash | ~12 m | ~425 | NG | 485 | Overweight | price | partly (stock name unclear) | CLAIM: +14% | low
C. Forecasts: Dixon revenue upgrade +24% FY27 / +40% FY28; IT medium-term margin 26–28%; JPM target 485.
D. Comment: Mostly news colour coding (green/red) with few levels. Possibly an older (July) episode; verify the date before using its levels.

### Video 31: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | oZgvDc8Oius
Useful: PARTLY
A. Key points
1. Day context: TCS results, GST Council meeting, Sensex weekly expiry; GIFT Nifty −40–50. Fed had already hiked 25 bp; minutes hint at one more hike this year (strong labour market, inflation).
2. After the RBI policy, a sharp recovery took the Nifty to its day high, but gains were given up into the close.
3. Sun Pharma alopecia drug: potential ~$300 m annual run rate in the US by FY29. PNB Housing green.
4. Bharti Airtel tariff hike effective today. Shriram Finance green despite costlier bank borrowing for NBFCs.
5. Inventurus (IKS): brokerage target ~₹2,200; FY29 CAGR: revenue ~35%, EBITDA 32%, EPS 26%.
6. Jubilant FoodWorks: LFL 4.1% vs ~5.5% expected; −23% in 1 year, −4% in 1 month; TTM P/E ~80x; ~3x mcap/sales; consolidated revenue +12% vs +20% a year ago → kept red.
7. Dixon JV with a Taiwan firm (60:40) for higher-margin active optical sub-assemblies.
8. Tata Power: 300 kWp floating solar pilot at Mulshi reservoir (Pune).
9. Paytm: Goldman raised its target from ₹1,500 to "₹270" (tmbw; probably a higher number). MDR could lift EBITDA ~40%. Green.
10. Deepak Fertilisers: after a long decline, a double bottom at ~₹1,295–1,300, a neckline breakout, and the downward trendline negated → trend reversal. +2.5% the previous day.
11. Senco Gold: revenue +31%, same-store sales +19%; strong Q3 seasonal demand (festive + weddings). Other jewellery stocks red.
12. Nifty rejected exactly at the 10-DEMA (high within 5 pts). House view: sell rallies on the index; a rally to the 20-DEMA is possible.
B. Rules
- **R1 Double-bottom neckline + trendline breakout.** Long when a stock in a long decline makes a double bottom and closes above both the neckline and the downtrend line. | swing/positional | NSE cash | weeks | close above the neckline | below the double bottom (~₹1,295) | NG (measured move = neckline + pattern height) | prior long downtrend | daily OHLC | yes | none | high
- **R2 10-DEMA rejection = sell rallies on the index.** In a downtrend, short Nifty when its high tags the 10-DEMA (±5 pts) and fails; the 20-DEMA is the next cap. | swing | Nifty | days | at the 10-DEMA | above the 20-DEMA (my suggestion) | NG | Nifty below the 10/20-DEMA | daily OHLC, EMAs | yes | none | high
- **R3 LFL miss vs consensus on a high-P/E QSR → avoid/short.** | swing | NSE consumer | days | after results with LFL below consensus by ≥1 pp and TTM P/E ≥60x (thresholds from this example) | NG | NG | — | results, consensus LFL | yes | none | medium
- **R4 Jeweller with SSSG ≥15% vs peers.** Long the one with strong SSSG plus Q3 seasonality, avoid the rest. | swing/positional | NSE jewellers | Q3 (Oct–Dec) | after the Q2 business update | NG | NG | festive + wedding season | business updates | yes | none | medium
- **R5 Brokerage CAGR-led target (IKS ₹2,200).** | positional | NSE cash | ~12 m | NG | NG | ₹2,200 | FY29 CAGR rev 35% / EBITDA 32% / EPS 26% | price | partly | CLAIM | low
C. Forecasts: Sun Pharma alopecia drug ~$300 m US run-rate by FY29; IKS ₹2,200; Fed one more hike "this year".
D. Comment: R1 and R2 are well-defined technical rules. Many numbers are garbled (Paytm target). The episode is probably also from earlier in 2026 (TCS results + RBI policy together).

### Video 32: Stock Market LIVE Cues |दिग्गज खिलाड़ियों के बीच Portfolio का मुकाबला,कौन मारेगा बाजी?| Khiladi No.1 | CNBC Awaaz. | t8GaIwFP-rM
Useful: PARTLY
A. Key points
1. Brent −2.5%; small caps −1%; autos up (Tata Motors PV +2%, TVS, M&M, Maruti, Ashok Leyland, Hero, Bajaj).
2. Pick: "Smitom/Sumitomo Chemicals" (tmbw) ~₹353 (+1.5%), recovering from lows; buy at CMP, SL 344, target 380.
3. Supriya Lifescience: SL 697, target 758 (entry NG).
4. Leela Palaces: uptrend, higher lows, sustainable bounces; target raised from 750 to 775–800 (positional).
5. Unnamed stock: support at the 20-day SMA; SL 122, target 135.
6. Unnamed stock: SL "28", target "335/33" (tmbw; probably SL 28, target 33).
7. Park Hotels mgmt: 7 hotels and ~321 keys in H2; "cross 350 keys by year-end" (tmbw); FY27–28 +558 keys and 11 hotels. Meghalaya PPP: 120 keys, ~₹100 cr, 3–4 years, signing on the 19th; Ujjain hotel of ~64 rooms by end-Dec; a 42-room hotel. Flurys is ~13% of revenue, adding 8–9 outlets by end-Dec, 135–140 outlets by year-end; Flurys business ₹100 cr this year → ~₹200 cr in 3 years.
B. Rules
- **R1 20-SMA support bounce.** | swing | NSE cash | 1–3 weeks | at the 20-SMA after a pullback | 122 | 135 | uptrend | daily OHLC | partly (stock unknown) | none | medium
- **R2 Sumitomo Chemical recovery.** | swing | NSE cash | NG | ~353 | 344 (−2.5%) | 380 (+7.6%) | recovering from lows | daily | yes | none | medium
- **R3 Supriya Lifescience.** | swing | NSE cash | NG | NG | 697 | 758 | — | daily | partly | none | medium
- **R4 Higher-lows momentum hold (Leela).** Trail targets up while the higher-low structure holds. | positional | NSE cash | weeks | hold | below the last higher low (NG) | 775–800 | HL structure | daily | yes | none | medium
C. Forecasts: Park Hotels +558 keys and 11 hotels in FY27–28; Meghalaya 120-key hotel in 3–4 years; Flurys ₹100 cr this year → ₹200 cr in 3 years, 135–140 outlets by year-end; Leela 775–800.
D. Comment: A portfolio-game format; the picks have clean SL/targets. The Park Hotels guidance is useful for fundamental tracking.

### Video 33: Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal | CNBC Awaaz. | tSysjbbr4WM
Useful: YES
A. Key points
1. ABB: holding day gains, bounce from the 10-DEMA, higher-high/higher-low structure. 7,400 CE ~₹220: buy, SL ₹190, target ₹280. Short calls exiting (OI −17,000 shares).
2. Zydus Life: pre-empting a breakout above 1,250. 1,240 CE: buy at ₹33–34, SL ₹29, target ₹45.
3. Lodha: expects the full retracement of the 930 → 1,300 rally of the last month; the 200-DMA is crucial support; short-term downtrend. 1,180 PE (current-month expiry) ~₹45: SL ₹30, target ₹80.
4. Reliance −3.5%: a decisive break of the 200-DMA; 1,285 was a crucial level, now broken. ~60 Nifty pts contribution; RIL ≈ 9–10% of Nifty profits. Speculation: FII profit-taking over the next month.
5. Unnamed stock: breakout from a 5-month consolidation (symmetrical triangle) on good volume. Buy at 145–145.5, SL 139, targets 157–158 (positional).
B. Rules
- **R1 10-DEMA bounce + short covering → buy CE.** | options | NSE stock options | 1–3 days | ABB 7,400 CE ~₹220 | ₹190 (−14%) | ₹280 (+27%) | HH-HL; strike OI falling | option chain OI, daily EMA | yes | none | high
- **R2 Pre-breakout CE.** Buy an ITM/ATM call just below a resistance (1,250) expecting a breakout. | options | NSE stock options | 1–5 days | 1,240 CE at ₹33–34 | ₹29 (−13%) | ₹45 (+34%) | price near resistance | OHLC, option prices | yes | none | medium
- **R3 Full-retracement PE (Lodha).** After a sharp 1-month rally (930 → 1,300, +40%) turns down, buy a current-month OTM put targeting a full retracement, with the 200-DMA as the final support. | options | NSE stock options | to monthly expiry | 1,180 PE ~₹45 | ₹30 (−33%) | ₹80 (+78%) | short-term downtrend | daily OHLC, 200-DMA | yes | none | medium
- **R4 Heavyweight 200-DMA decisive break → bearish.** A close below the 200-DMA with a ≥3% fall = avoid/short. | swing | NSE large caps | days–weeks | the close below the 200-DMA | NG | NG | key level (1,285) also broken | daily OHLC, 200-DMA | yes | none | medium
- **R5 5-month symmetrical-triangle breakout with volume.** | positional | NSE cash | weeks | 145–145.5 | 139 (−4.3%) | 157–158 (+8.6%) | volume > average (multiple NG) | daily OHLCV | yes (pattern detection needed) | none | high
C. Forecasts: Lodha full retracement toward ~930 with the 200-DMA as support (current month); FII lightening India over the next month (speculation).
D. Comment: Premium stops are tighter here (−13% to −14%) than in V26 (−20% to −30%). A "full retracement" target on R3 is aggressive; the 200-DMA may stop it early.

### Video 34: Market Expert Outlook With Vikas Khemani & Shrikant Chouhan | 10 Ke Damdar Trades | Trading Stocks | CNBC Awaaz. | trzdlyLm2Yk
Useful: YES
A. Key points
1. Nifty −150 from its high, below 25,900; Bank Nifty −400; IT −1.5–1.93% (Mphasis −3% after a block deal; LTIM, Coforge −2%). PowerGrid +4% on a big order; defence index +2.5%, HAL +4% to a lifetime high.
2. Paras Defence (~1,548): two days of strong traction after a breakout, OK volume. Buy at CMP, SL 1,500, target 1,620.
3. CG Power (820–822): bullish reversal pattern. Buy, SL 810, T1 840, T2 855–858 (if 840 is crossed).
4. CarTrade (2,691–2,692): positive crossover on momentum indicators. SL 2,575, target 2,970.
5. Siemens Energy (ENRIN, 3,418): small rounding bottom on the daily. SL 3,270, target 3,730.
6. Pidilite: breakout on daily and weekly. Immediate target 1,680; important support ~1,570.
7. BEML (~2,470): buy, SL 2,420, target 2,570 (also "2,580 range").
8. Maruti: strong run to ~14,300, then an 8–9-day pullback that held the 10/20-DEMA (reversal from the 20-DEMA); crossed the 10-DEMA today → buy, SL 13,600, target 13,900.
9. ABB: sharp run-up, minor profit booking, support at the 10-DEMA, uptick → buy, SL 7,300, target 7,600.
10. Eternal: good OI additions around 10:00 AM; crossing the morning high ("489"/"409", tmbw). Target 418; intraday support 402–403 (day low); hold.
11. Vikas Khemani: after a 2-year "vanvas" with no returns, the mood is better (market +12% in recent months). FII shorts covered as the AI euphoria reversed. Expect 15% earnings growth → 15% return in a normal situation. Defence is structurally positive, but beware valuations in high-growth sectors.
12. OFS: SAIL 3.5% + 3.5% green shoe (~₹4,280 cr), retail 10% allocation, retail portion opens tomorrow. FY OFS ~₹55,000 cr ex-SAIL, ~₹59,000 cr incl. SAIL vs an ₹80,000 cr target (70–75% done); last year ~₹14,500 cr. LIC was 53% of OFS money; SAIL ~7%. IDBI Bank disinvestment ₹26,500 cr.
13. Nifty in a range: resistance ~26,000; 25,800 very important today.
B. Rules
- **R1 10/20-DEMA pullback, 10-DEMA reclaim (Maruti).** After a strong run-up, an 8–9-day pullback holding the 20-DEMA, buy when the close crosses back above the 10-DEMA. | swing | NSE cash/futures | 1–2 weeks | the 10-DEMA reclaim close | 13,600 (below the 20-DEMA) | 13,900 | prior run-up; pullback 5–10 days | daily OHLC, 10/20 EMA | yes | none | high
- **R2 10-DEMA first-touch after a run-up (ABB).** | swing | NSE cash | 1–2 weeks | at the 10-DEMA bounce | 7,300 | 7,600 | minor profit booking only | daily OHLC, 10 EMA | yes | none | high
- **R3 Post-breakout day-2 traction (Paras).** | swing | NSE cash | 1–2 weeks | ~1,548 | 1,500 (−3.1%) | 1,620 (+4.7%) | 2 days of traction after the breakout; volume OK | daily OHLCV | yes | none | medium
- **R4 Bullish reversal (CG Power) with staged targets.** | swing | NSE cash | days | 820–822 | 810 | 840 / 855–858 | — | daily | yes | none | medium
- **R5 Momentum-indicator crossover (CarTrade).** | swing | NSE cash | weeks | ~2,691 | 2,575 (−4.3%) | 2,970 (+10.4%) | indicator unspecified (NG) | daily | partly | none | medium
- **R6 Rounding bottom (Siemens Energy).** | swing/positional | NSE cash | weeks | ~3,418 | 3,270 (−4.3%) | 3,730 (+9.1%) | small rounding bottom on the daily | daily | partly (pattern detection) | none | medium
- **R7 Daily + weekly breakout (Pidilite).** | swing | NSE cash | weeks | breakout CMP (NG) | ~1,570 (support) | 1,680 | breakout on both timeframes | daily + weekly | yes | none | medium
- **R8 BEML range return.** | swing | NSE cash | days | ~2,470 | 2,420 | 2,570 | — | daily | yes | none | medium
- **R9 Morning OI addition + morning-high break (Eternal).** Intraday long when OI rises sharply by ~10:00 AM and price breaks the morning high. | intraday | NSE F&O stocks | intraday | the morning-high break | day low (402–403) | 418 | OI addition by 10:00 | intraday OI and price | yes | none | medium
- **R10 OFS supply filter.** Expect a day-0 weakness of ~5% on OFS (SAIL −5% in the headlines); avoid longs into the OFS window. | other (event) | NSE PSU | OFS days | NG | NG | NG | OFS size (3.5% + 3.5% green shoe) | OFS calendar, prices | yes | none | medium
- **R11 Earnings growth = expected return (Khemani).** Normal-year Nifty return ≈ earnings growth ≈ 15%. | investing | Nifty | 1 y | — | — | — | — | Nifty EPS growth vs returns | yes | CLAIM: 15% | medium
C. Forecasts: Nifty normal-year return ~15% (FY27/28, Khemani); govt OFS ~₹59,000 cr of the ₹80,000 cr target this FY; Nifty resistance 26,000 (near term).
D. Comment: R1 and R2 match V33/V26 (ABB at the 10-DEMA appears twice → consistent house setup). Clean SL/targets; reward:risk ~1.5–2.5. The Eternal price is garbled ("489" vs "409").

---

## 1. Top 10 most promising rules

1. **V34-R1 / V33-R1: 10/20-DEMA pullback + 10-DEMA reclaim.** Repeated by several experts across videos and fully mechanical (EMA cross + prior run-up); easy to backtest on NSE large caps.
2. **V12-R1: Nifty IT Emkay zone 31,700–32,900, SL 30,400, T 39,000.** Exact levels, ~1:3.5 reward:risk, and the index was at 32,765 on 1 Dec (V19), so live now.
3. **V26-R1: Buy the CE at a strike where call writers are unwinding.** Needs strike-wise OI but is testable; the stop/target rules (−30%/+58%) can be standardised.
4. **V31-R2: Sell index rallies at the 10-DEMA while below the 10/20-DEMA.** Precise touch rule (±5 pts), cheap to test on Nifty daily.
5. **V31-R1: Double-bottom + neckline + downtrend-line breakout.** Three confirmations reduce false breakouts; a measured-move target is possible.
6. **V33-R5: 5-month symmetrical-triangle breakout on volume.** Long base plus volume filter; clear SL/target (−4.3%/+8.6%).
7. **V16-R1: Nifty forward P/E ≤16x buy / ≥20x trim (corrected).** A simple valuation band with a long data history.
8. **V1-R1: Order-loss panic with ≥5x first-hour volume, broker says immaterial → mean reversion.** A distinct, quantifiable event filter.
9. **V5-R2: Block-deal direction depends on the counterparty.** The packet shows opposite outcomes (+4.5% vs −3.4%), so an event study could build a useful filter.
10. **V19-R1: INR appreciation → IT margin −30–60 bp per 1%.** A quantified macro sensitivity for sizing an IT sector tilt.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-14_06,cnbctv18-20050293,"Bharat Electronics shares lead Nifty 50 losses on Tuesday - Here is the key trigger why","Order-loss panic fade: long large-cap after lost-bid news with first-hour volume >=5x 20D same-window avg and intraday fall >=3.5% when broker says impact immaterial",swing,NSE cash large caps,"intraday to 1-5 days","event-day close or next open","number not given (suggest below event-day low)","number not given (test day+1/+3/+5)","news = lost order/bid; broker says immaterial","1-min volume, 20D same-window volume, news timestamps",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20050293,"Bharat Electronics shares lead Nifty 50 losses on Tuesday - Here is the key trigger why","Fixed-price buyback arbitrage: buy below tender price (NIIT Rs220, up to 82.5 lakh shares) and tender",other,NSE cash,until record date and settlement,"market price below Rs220",number not given,"tender or sell after acceptance","acceptance ratio not given","buyback terms, acceptance ratios",yes,number not given,medium
Packet_2026-12-14_06,cnbctv18-20050293,"Bharat Electronics shares lead Nifty 50 losses on Tuesday - Here is the key trigger why","USFDA VAI status -> long pharma stock",positional,NSE pharma,number not given,on VAI announcement,number not given,number not given,facility revenue share not given,"USFDA classification dates, prices",yes,none,low
Packet_2026-12-14_06,cnbctv18-20050103,"Sensex Today | Stock Market LIVE Updates: GIFT Nifty trades higher; Brent slips below $90","Dr Reddy's long (Sudarshan Sukhani)",swing,NSE cash,number not given,number not given,Rs1350,number not given,none,daily price,partly,none,medium
Packet_2026-12-14_06,cnbctv18-20050103,"Sensex Today | Stock Market LIVE Updates: GIFT Nifty trades higher; Brent slips below $90","Copper recovery (~$12300/t) -> long cable/wire stocks (RR Kabel, KEI, Polycab)",positional,NSE cash,number not given,number not given,number not given,number not given,copper trend before Fed decision,"LME copper, stock prices",partly,none,low
Packet_2026-12-14_06,cnbctv18-20050103,"Sensex Today | Stock Market LIVE Updates: GIFT Nifty trades higher; Brent slips below $90","APL Apollo open-offer window tracking 15-29 Jan 2027",other,NSE cash,15-29 Jan 2027,number not given,number not given,number not given,offer price not given,"open offer price, market price",partly,none,low
Packet_2026-12-14_06,cnbctv18-20050103,"Sensex Today | Stock Market LIVE Updates: GIFT Nifty trades higher; Brent slips below $90","Stock-split board meeting event study (Navin Fluorine 11 Dec)",other,NSE cash,+-5 days,number not given,number not given,number not given,none,"split dates, prices",yes,none,low
Packet_2026-12-14_06,livemint-11795857586886,"After an 85% surge in 6 months, HSBC sees another 28% upside in jewellery stock Kalyan Jewellers; up 878% in 5 years","Kalyan Jewellers long to HSBC target",positional,NSE cash,~12 months,"CMP (~Rs648 implied)",number not given,Rs830,ATM store rollout on schedule,"price, store count",partly,CLAIM 28% upside,medium
Packet_2026-12-14_06,livemint-11795857586886,"After an 85% surge in 6 months, HSBC sees another 28% upside in jewellery stock Kalyan Jewellers; up 878% in 5 years","Falling gold -> jeweller gram volume rises while bill value falls",investing,NSE jewellers,quarterly,number not given,number not given,number not given,gold fall size not given,"SSSG, gold price",yes,CLAIM channel check,medium
Packet_2026-12-14_06,cnbctv18-20046482,"Global cues, rising crude oil prices drag Sensex 852 points lower; Nifty slips below 25,700","Tata Steel buy on declines in Rs150-155 support zone",swing,NSE cash,number not given,Rs150-155,"number not given (suggest close <150)",number not given,basing-out pattern,daily OHLC,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046482,"Global cues, rising crude oil prices drag Sensex 852 points lower; Nifty slips below 25,700","Growth streak momentum: long after 6 consecutive months of >20% YoY growth (Force Motors)",positional,NSE auto,monthly,at 6th monthly print,number not given,number not given,growth metric not given,monthly sales data,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046482,"Global cues, rising crude oil prices drag Sensex 852 points lower; Nifty slips below 25,700","Monthly volume update long (Adani Ports)",swing,NSE cash,1-5 days,on monthly update,number not given,number not given,growth % not given,monthly cargo data,partly,none,low
Packet_2026-12-14_06,cnbctv18-20041710,"Nifty 500: Siemens Energy India jumps 7% as profit surges 82%; LG Electronics falls on block deal","Earnings surprise momentum: long after PAT >80% YoY and revenue >30% YoY with margin expansion",swing,NSE cash,1-20 days,open after results,number not given,number not given,"PAT YoY >80%, revenue YoY >30%","results, prices",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20041710,"Nifty 500: Siemens Energy India jumps 7% as profit surges 82%; LG Electronics falls on block deal","Block deal direction study: same event gave Schaeffler +4.5% (6.5% equity) and LG -3.4% (2.05%)",other,NSE cash,day 0-5,number not given,number not given,number not given,"buyer/seller identity, deal price vs prior close",NSE block/bulk deal data,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20041710,"Nifty 500: Siemens Energy India jumps 7% as profit surges 82%; LG Electronics falls on block deal","Jupiter Wagons positional long on FY30 targets",positional,NSE cash,multi-year,open after commentary,number not given,FY30 targets,internal funding,guidance tracking,partly,"CLAIM Rs8000-10000 cr revenue FY30 at 16-17% margin",low
Packet_2026-12-14_06,cnbctv18-20041710,"Nifty 500: Siemens Energy India jumps 7% as profit surges 82%; LG Electronics falls on block deal","US tariff headline -> textile exporter weakness",swing,NSE textiles,days,number not given,number not given,number not given,US tariff 25% proposed,"news, prices",partly,none,low
Packet_2026-12-14_06,et-136315690,"Stronger rupee aids Indian bonds amid fears of larger RBI rate hike","Oil down + INR up (below 92/$) on FPI inflows -> G-sec relief",macro,India G-sec,days,number not given,number not given,number not given,Brent down and INR up same day,"Brent, USD/INR, FPI flows, 10Y yield",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046963,"Will S&P 500 hit 8,000 this year? Here's what Citigroup thinks","Citi S&P 500 YE2027 target 8300",macro,US index,to Dec 2027,number not given,number not given,8300,"Fed peak Q1, easing H2",S&P level,yes,CLAIM,high
Packet_2026-12-14_06,cnbctv18-20046963,"Will S&P 500 hit 8,000 this year? Here's what Citigroup thinks","QIP for debt retirement -> long (Hubtown Rs600 cr)",other,NSE cash,number not given,number not given,number not given,number not given,QIP price not given,"QIP filings, prices",partly,none,low
Packet_2026-12-14_06,et-136358570,"HAL, SAIL among 10 PSU stocks that saw biggest rise in govt holding in Q2. How many do you own?","Track change in govt shareholding % (not value) QoQ; falling % flags OFS supply (Gemini value-based rule is circular)",investing,NSE PSU,quarterly,number not given,number not given,number not given,govt holding % change,shareholding pattern,yes,none,medium
Packet_2026-12-14_06,et-136176736,"Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates","MCX silver buy near Rs147000 support, target Rs149000",swing,MCX silver,days,near Rs147000,"number not given (suggest close <147000)",Rs149000,after 2-session fall/oversold,MCX daily/hourly,yes,none,medium
Packet_2026-12-14_06,et-136176736,"Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates","MCX gold range: buy near Rs121000, exit near Rs127000",swing,MCX gold,days-weeks,near Rs121000,number not given,near Rs127000,range holds,MCX daily,yes,none,medium
Packet_2026-12-14_06,et-136176736,"Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates","Spot gold exit at $3630-3660 resistance",swing,spot gold,days,number not given,number not given,$3630-3660,none,XAU/USD,yes,none,medium
Packet_2026-12-14_06,et-136176736,"Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates","Spot silver exit at $43.50-44.00 resistance",swing,spot silver,days,number not given,number not given,$43.50-44.00,none,XAG/USD,yes,none,medium
Packet_2026-12-14_06,et-136176736,"Gold gains 1%, silver rallies 2.5% on MCX; ETFs surge up to 6%: Gold Silver Rates Live Updates","Two-day steep drop oversold bounce in precious metals",swing,MCX gold/silver,1-3 days,after 2nd down day,number not given,number not given,drop size not given,daily OHLC,yes,none,low
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","GE Power India long in Rs510-520 support zone",positional,NSE cash,weeks-months,Rs510-520,Rs510,Rs720-725,none,daily OHLC,yes,none,high
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","Radico Khaitan long (pattern labelled inverted cup-and-handle = bearish; label suspect)",positional,NSE cash,number not given,CMP near lifetime high,Rs4470,Rs5300,pattern label conflict,daily OHLC,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","Sanofi India long only on close above Rs3400 hurdle",positional,NSE cash,number not given,close >Rs3400,number not given,number not given,margin 22%->33%,daily OHLC,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","CG Power long to Citi target Rs1100",positional,NSE cash,~12 months,~Rs804,number not given,Rs1100,power equipment cycle,price,partly,CLAIM 37% upside,medium
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","Gold-loan NBFC regulatory scrutiny -> avoid/short",swing,NSE NBFC,days,on regulatory news,number not given,number not given,day-0 fall 3-4%,"news, prices",partly,none,low
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","Avoid mega IPOs (>=$1bn) post-listing",investing,HK/India IPOs,3-12 months,number not given,number not given,number not given,issue size >=$1bn,IPO database,yes,CLAIM 8 of 10 below issue,high
Packet_2026-12-14_06,cnbctv18-20043933,"Sensex Today | Stock Market LIVE Updates: Nifty nears 25,950; Infosys top gainer","Split/bonus record-date run-up",other,NSE cash,announcement to record date,on announcement,number not given,before record date,none,corporate actions,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20048698,"Nvidia loses $330 billion in market value after report on delayed 10-Q filing","Delayed SEC filing shock -> avoid/short sector peers day 0",swing,US semis,1-3 days,short on gap-down,"number not given (Gemini stop not in source)",number not given,delayed filing headline,"news timestamps, intraday prices",partly,none,low
Packet_2026-12-14_06,bs-126112700177,"Nifty IT index flags breakout from 3 important chart patterns; details here","Emkay Nifty IT accumulation 31700-32900",positional,Nifty IT index/ETF,months,31700-32900,30400,39000,"inverse H&S + golden cross",index daily/weekly,yes,none,high
Packet_2026-12-14_06,bs-126112700177,"Nifty IT index flags breakout from 3 important chart patterns; details here","PL weekly close above 33300 trendline with higher volume",positional,Nifty IT,weeks-months,weekly close >33300,weekly close <30100,"35500 then 38000-39000","RSI ~63, RS vs Nifty rising",weekly OHLCV,yes,none,high
Packet_2026-12-14_06,bs-126112700177,"Nifty IT index flags breakout from 3 important chart patterns; details here","Sector/Nifty200 ratio bounce from multi-year (2012) support -> overweight sector",positional,NSE sector indices,months,ratio bounce,number not given,number not given,ratio support held,ratio history,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20044902,"Kospi gains, Nikkei slips; Asian markets mixed as AI stocks rebound","Korea monthly exports strongly positive -> overweight semis/AI",macro,Asia/US semis,monthly,after Korea trade data,number not given,number not given,threshold not given,"Korea export data, SOX",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20044902,"Kospi gains, Nikkei slips; Asian markets mixed as AI stocks rebound","Morgan Stanley add cyclicals/AI; S&P 8700 by end-2027",macro,US equities,to end-2027,number not given,number not given,8700,none,index,yes,CLAIM,medium
Packet_2026-12-14_06,et-136714051,"India rate swaps signal traders see end to RBI's hiking cycle","Post-peak-hike duration buy: 1s5s OIS <0 after hike and 10Y falling from 1-month high",macro,India G-sec,weeks-months,1s5s <0 after hike,number not given,curve re-steepening (number not given),Brent falling,"OIS curve, 10Y",yes,none,medium
Packet_2026-12-14_06,livemint-11796205817463,"Back with a bang! After 14% fall in a year, Redtape shares jump 7% defying Sensex, Nifty crash - Rally reason explained","52-week-low high-volume reversal with YoY margin expansion",swing,NSE small/mid,weeks,close of volume day,below 52-week low (Rs101),"52-week high Rs158.99 or trailing","price within 5% of 52w low (assumption), volume >=3x 20D (assumption), market down day",OHLCV and quarterly results,yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046532,"Why Ankit Jain sees opportunities in Indian equities despite the rally | Explained","Nifty 1-yr forward P/E <=16x buy, >=20-20.5x trim (10-yr avg)",investing,Nifty 50,months-years,fwd P/E <=16x,number not given,fwd P/E >=20x,none,forward EPS history,yes,none,high
Packet_2026-12-14_06,cnbctv18-20046532,"Why Ankit Jain sees opportunities in Indian equities despite the rally | Explained","Private bank value zone: >=1 SD below mean, P/B ~2x, credit growth >=15%",investing,NSE private banks,1-3 years,conditions met,number not given,mean P/B reversion,none,"P/B history, credit growth",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046532,"Why Ankit Jain sees opportunities in Indian equities despite the rally | Explained","Exporter tilt after ~15% relative currency depreciation plus FTA pipeline",investing,NSE exporters,1-3 years,depreciation >=15%,number not given,number not given,FTA progress,"REER, sector returns",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20046532,"Why Ankit Jain sees opportunities in Indian equities despite the rally | Explained","De-risk before RBI meeting when 50bp hike expected and CPI above band",macro,Nifty,event window,before meeting,number not given,after policy,CPI above 6% (RBI band is 2-6%),"CPI, policy dates",yes,none,medium
Packet_2026-12-14_06,et-136206965,"Gold steady, heads for weekly gain as markets await Fed signals","Spot gold daily close below $3400 -> exit/short; re-enter above",swing,spot gold/COMEX,days-weeks,daily close <$3400,number not given,close back above $3400,"equity weakness, high Fed hike odds","XAU daily, S&P, FedWatch",yes,none,high
Packet_2026-12-14_06,et-136206965,"Gold steady, heads for weekly gain as markets await Fed signals","China net gold imports via HK MoM up to multi-month high -> bullish bias",macro,gold,monthly,after HK data,number not given,number not given,MoM >0 and >=6-month high,HK trade data,yes,none,medium
Packet_2026-12-14_06,et-136311305,"Dollar hovers near 20-month high ahead of US labour data","DXY >104.5 at 20-month high -> long USD / underweight INR assets",macro,FX,days-weeks,DXY >104.50,number not given,number not given,hike expectations rising,"DXY, US 2Y",yes,none,medium
Packet_2026-12-14_06,et-136311305,"Dollar hovers near 20-month high ahead of US labour data","Avoid long USD/JPY near 160 into BoJ meeting",macro,FX,days,~159.5+,number not given,after BoJ/intervention,BoJ meeting within days,"USD/JPY, BoJ calendar",yes,none,medium
Packet_2026-12-14_06,bs-126120100253,"Nifty IT falls 2% as rupee, AI rally weigh on sentiment; TechM top loser","INR appreciation filter: underweight IT when USD/INR falls >=1% in a month",positional,NSE IT,monthly-quarterly,INR up >=1% (assumption),number not given,number not given,hedge book,"USD/INR, IT margins",yes,CLAIM 30-60bp margin per 1%,high
Packet_2026-12-14_06,bs-126120100253,"Nifty IT falls 2% as rupee, AI rally weigh on sentiment; TechM top loser","First-ever buyback board meeting run-up (any sector)",other,NSE cash,announcement to meeting,on announcement,number not given,at/before meeting,first-ever buyback,corporate announcements,yes,none,medium
Packet_2026-12-14_06,et-136331785,"Indian bonds inch up in thin trade ahead of RBI meet","10Y fails to sustain above 7.30% with liquidity surplus -> buy duration",macro,India G-sec,days-weeks,"10Y >=7.28% without close >7.30%","close >7.32% (suggestion)",7.20-7.23%,liquidity surplus,"10Y daily, RBI liquidity",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20045171,"CCL Products raises FY27 volume growth guidance to 15-20%, sees momentum continuing","Mid-year volume guidance upgrade -> long (CCL 10-15% to 15-20%)",positional,NSE cash,months,after announcement,number not given,number not given,input cost tailwind,"guidance history, prices",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20048041,"Paras Defence shares jump 14% after Airbus partnership sends stock to 52-week high","Global OEM partnership + 52-week high -> buy first pullback",positional,NSE defence,weeks,pullback (size not given),recent swing low (number not given),number not given,news + 52-week high,"OHLC, news",partly,none,low
Packet_2026-12-14_06,cnbctv18-20051817,"HFCL shares in 5% upper circuit after board approves demerger of EPC, system integration business","Demerger of loss-making WC-heavy unit -> long parent (HFCL 1:10)",positional,NSE cash,announcement to listing,day after announcement,number not given,at demerged-entity listing,"spun-off EBIT <0, entitlement ratio known","segment EBIT, record date",yes,none,medium
Packet_2026-12-14_06,cnbctv18-20051817,"HFCL shares in 5% upper circuit after board approves demerger of EPC, system integration business","Exclude LT-ASM Stage 3 stocks from intraday/leveraged strategies (100% margin, 5% band)",other,NSE,all,not applicable,not applicable,not applicable,ASM list membership,NSE ASM lists,yes,none,high
Packet_2026-12-14_06,cnbctv18-20043416,"US stock market today: Dow Jones jumps 510 points, S&P 500 rises 1.2%, Nasdaq gains 1.7%","Rare midday official China support statement -> long China",swing,China/HK,1-5 days,after statement,number not given,number not given,unscheduled midday statement,"news timestamps, CSI 300",partly,none,low
Packet_2026-12-14_06,cnbctv18-20043416,"US stock market today: Dow Jones jumps 510 points, S&P 500 rises 1.2%, Nasdaq gains 1.7%","Hot PCE print -> underweight high-valuation tech",macro,US tech,weeks,after hot PCE,number not given,number not given,PCE above consensus,"PCE surprises, NDX",yes,none,low
Packet_2026-12-14_06,cnbctv18-20043416,"US stock market today: Dow Jones jumps 510 points, S&P 500 rises 1.2%, Nasdaq gains 1.7%","Middle East energy infrastructure attack -> long crude",swing,Brent/MCX crude,days,on confirmed attack,number not given,on supply stabilisation,none,"news, crude prices",partly,none,low
Packet_2026-12-14_06,frGfi_fwN5g,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Call-writer unwinding -> buy that strike CE (BHEL 420 CE)",options,NSE stock options,intraday-2 days,~Rs11.40,Rs8,Rs18,"strike OI falling with price up, sector momentum","strike-wise OI, option prices",yes,none,high
Packet_2026-12-14_06,frGfi_fwN5g,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Neckline retest after price+volume breakout -> buy ATM CE (BDL 1180 CE)",options,NSE stock options,intraday-swing,above Rs40 (~42),Rs32,Rs70-80,breakout volume above average,"OHLCV, option chain",yes,none,high
Packet_2026-12-14_06,frGfi_fwN5g,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Maruti 13900 CE buy",options,NSE stock options,intraday-swing,number not given,Rs200,"Rs270 / Rs310",none,option prices,partly,none,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","Crude-index inverse: bias Nifty long when Brent falls sharply",macro,Nifty,daily,number not given,number not given,number not given,fall threshold not given,"Brent, Nifty returns",yes,none,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","Nifty path map 24800 -> 23800 -> 26000",positional,Nifty,weeks-months,"sell ~24800 / buy ~23800",number not given,"23800 / 26000",sequence dependent,Nifty daily,yes,CLAIM,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","Bank Nifty path map 60000 -> 56000 -> 62000 (transcript said 620000; may be wrong)",positional,Bank Nifty,weeks-months,"sell ~60000 / buy ~56000",number not given,"56000 / 62000",none,Bank Nifty daily,yes,CLAIM,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","KFin Tech: buy on weekly close above Rs1000 (dips to ~800 ok), target Rs5000",investing,NSE cash,3-4 years,weekly close >Rs1000,number not given,Rs5000,consolidation after 2023 run,weekly OHLC,yes,CLAIM 5x,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","L&T (implied) above 3850 play for 4600",positional,NSE cash,number not given,above 3850,number not given,4600,Middle East calming,daily OHLC,yes,none,medium
Packet_2026-12-14_06,hrzmk9Cz24Q,"Sushil Kedia Latest | Sushil Kedia Today | Sushil Kedia CNBC Today | Sushil Kedia Zee Business","Prefer outside-index banks (Bandhan, BoI, UCO) over index heavyweights",positional,NSE banks,months,number not given,number not given,number not given,none,returns vs Bank Nifty,yes,CLAIM,low
Packet_2026-12-14_06,ihBIiUqkRHA,"FIIs & DIIs Bought, So Who Sold? Anil Singhvi on Crude Fall and Market Liquidity Crisis","FII index-futures long % rising from low (26%) with 2 days FII cash buying >=Rs5000 cr -> bullish",positional,Nifty,days-weeks,"long% rising from <30% (assumption) + 2 days FII buying",number not given,"long% >60-70% (number not given)",none,NSE participant-wise OI,yes,none,medium
Packet_2026-12-14_06,ihBIiUqkRHA,"FIIs & DIIs Bought, So Who Sold? Anil Singhvi on Crude Fall and Market Liquidity Crisis","MF net equity inflow collapse (~33000 to ~7000 cr) = retail profit-taking signal",macro,Nifty,monthly,number not given,number not given,number not given,inflow drop ~80% MoM,AMFI monthly data,yes,none,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","50-SMA pullback reversal after rally (TVS Motor)",swing,NSE cash,2-6 weeks,~4365,4275,4550/4575,"prior rally, 2-week pullback to 50-SMA","daily OHLC, 50-SMA",yes,none,high
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Retracement-support pharma long (Lupin)",positional,NSE cash,weeks,~2100,2060,"2200 (transcript said 220; may be wrong)",pharma index outperforming,"daily OHLC, Fib levels",yes,none,medium
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","HH-HL fresh breakout (Eicher Motors)",swing,NSE cash,number not given,breakout day (number not given),8275,8575,higher highs/higher lows,daily OHLC,partly,none,medium
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Support-break short in LH-LL trend (City Union Bank)",swing,NSE cash/futures,number not given,on support break,210,"199.5 (transcript said 1995; may be wrong)",LH-LL trend,daily OHLC,yes,none,medium
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","NTPC bullish candle long",swing,NSE cash,1-5 days,~320,313,334,bullish candle,daily OHLC,yes,none,medium
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Godrej Consumer reversal long",swing,NSE cash,number not given,"'93 94' (transcript may be wrong)",890,935,reversal signs,daily,partly,none,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Unnamed stock long SL 190 target 215",swing,NSE cash,number not given,number not given,190,215,none,number not given,no,none,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Apollo Tyres breakout long",swing,NSE cash,number not given,breakout,number not given,475,auto sector strength,daily,partly,none,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Accumulate IP-driven defence when out of favour",investing,NSE defence,1-3 years,when out of favour (drawdown not given),number not given,number not given,"tech/IP led, good balance sheet","drawdowns, order flow",partly,none,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Overweight chemicals/textiles export theme",investing,NSE chemicals/textiles,1-3 years,number not given,number not given,number not given,"EU ~9% capacity offline, China de-prioritised",sector data,partly,CLAIM,low
Packet_2026-12-14_06,jGHt235YGiI,"Market Expert Outlook With Ashish Chaturmohta & Gurmeet Chadha| 10 Ke Damdar Trades | Trading Stocks","Nifty 25750 intraday resistance: no fresh longs below it after stalled recovery",intraday,Nifty,intraday,number not given,number not given,number not given,day high 25754,intraday OHLC,yes,none,medium
Packet_2026-12-14_06,kcC1pIlZcBc,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Nifty inside-day range breakout",swing,Nifty,1-3 days,"above inside-day high / below low",opposite side of range,number not given,none,daily OHLC,yes,none,medium
Packet_2026-12-14_06,kcC1pIlZcBc,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Hold Nifty longs overnight only on close near day high",intraday,Nifty,overnight,close,number not given,next day,closeness threshold not given,intraday OHLC,yes,none,medium
Packet_2026-12-14_06,kcC1pIlZcBc,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Strategic acquisition completing value chain -> long acquirer, avoid competitor",other,NSE defence,days,after deal news,number not given,number not given,stake >=26% triggers open offer,"deal news, prices",partly,none,low
Packet_2026-12-14_06,kcC1pIlZcBc,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","JPM Overweight target 485 vs CMP 425 (stock name unclear)",positional,NSE cash,~12 months,~425,number not given,485,none,price,partly,CLAIM +14%,low
Packet_2026-12-14_06,oZgvDc8Oius,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Double bottom + neckline + downtrend-line breakout (Deepak Fertilisers ~1295-1300)",swing,NSE cash,weeks,close above neckline,below double bottom (~1295),measured move (number not given),prior long downtrend,daily OHLC,yes,none,high
Packet_2026-12-14_06,oZgvDc8Oius,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Sell Nifty rallies at 10-DEMA (+-5 pts) while below 10/20-DEMA",swing,Nifty,days,at 10-DEMA,above 20-DEMA (suggestion),number not given,Nifty below 10/20-DEMA,"daily OHLC, EMAs",yes,none,high
Packet_2026-12-14_06,oZgvDc8Oius,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","LFL miss vs consensus on high-PE QSR -> avoid/short (Jubilant LFL 4.1% vs 5.5%, PE 80x)",swing,NSE consumer,days,"after results, LFL miss >=1pp, TTM PE >=60x",number not given,number not given,none,"results, consensus LFL",yes,none,medium
Packet_2026-12-14_06,oZgvDc8Oius,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Jeweller with SSSG >=15% into Q3 festive/wedding season -> long; avoid rest",positional,NSE jewellers,Oct-Dec,after Q2 business update,number not given,number not given,festive + wedding season,business updates,yes,none,medium
Packet_2026-12-14_06,oZgvDc8Oius,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","IKS brokerage target ~Rs2200 on FY29 CAGR",positional,NSE cash,~12 months,number not given,number not given,Rs2200,"rev CAGR 35%, EBITDA 32%, EPS 26%",price,partly,CLAIM,low
Packet_2026-12-14_06,t8GaIwFP-rM,"Stock Market LIVE Cues |दिग्गज खिलाड़ियों के बीच Portfolio का मुकाबला,कौन मारेगा बाजी?| Khiladi No.1","20-SMA support bounce (unnamed stock)",swing,NSE cash,1-3 weeks,at 20-SMA,122,135,uptrend,daily OHLC,partly,none,medium
Packet_2026-12-14_06,t8GaIwFP-rM,"Stock Market LIVE Cues |दिग्गज खिलाड़ियों के बीच Portfolio का मुकाबला,कौन मारेगा बाजी?| Khiladi No.1","Sumitomo Chemical (transcript may be wrong) recovery long",swing,NSE cash,number not given,~353,344,380,recovering from lows,daily,yes,none,medium
Packet_2026-12-14_06,t8GaIwFP-rM,"Stock Market LIVE Cues |दिग्गज खिलाड़ियों के बीच Portfolio का मुकाबला,कौन मारेगा बाजी?| Khiladi No.1","Supriya Lifescience long",swing,NSE cash,number not given,number not given,697,758,none,daily,partly,none,medium
Packet_2026-12-14_06,t8GaIwFP-rM,"Stock Market LIVE Cues |दिग्गज खिलाड़ियों के बीच Portfolio का मुकाबला,कौन मारेगा बाजी?| Khiladi No.1","Higher-lows momentum hold, raise targets (Leela Palaces 750 -> 775-800)",positional,NSE cash,weeks,hold,below last higher low (number not given),775-800,higher-low structure,daily,yes,none,medium
Packet_2026-12-14_06,tSysjbbr4WM,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","10-DEMA bounce + short covering -> buy CE (ABB 7400 CE)",options,NSE stock options,1-3 days,~Rs220,Rs190,Rs280,"HH-HL, strike OI falling","option chain OI, daily EMA",yes,none,high
Packet_2026-12-14_06,tSysjbbr4WM,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Pre-breakout CE below resistance 1250 (Zydus 1240 CE)",options,NSE stock options,1-5 days,Rs33-34,Rs29,Rs45,price near resistance,"OHLC, option prices",yes,none,medium
Packet_2026-12-14_06,tSysjbbr4WM,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Full-retracement PE after 1-month +40% rally turns down (Lodha 1180 PE current month)",options,NSE stock options,to monthly expiry,~Rs45,Rs30,Rs80,"short-term downtrend, 200-DMA support","daily OHLC, 200-DMA",yes,none,medium
Packet_2026-12-14_06,tSysjbbr4WM,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","Heavyweight decisive 200-DMA break with >=3% fall -> avoid/short (Reliance below 1285)",swing,NSE large caps,days-weeks,close below 200-DMA,number not given,number not given,key level also broken,"daily OHLC, 200-DMA",yes,none,medium
Packet_2026-12-14_06,tSysjbbr4WM,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","5-month symmetrical triangle breakout with volume",positional,NSE cash,weeks,145-145.5,139,157-158,volume above average,daily OHLCV,yes,none,high
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","10/20-DEMA pullback then 10-DEMA reclaim after run-up (Maruti)",swing,NSE cash/futures,1-2 weeks,10-DEMA reclaim close,13600,13900,"prior run-up, 8-9 day pullback held 20-DEMA","daily OHLC, 10/20 EMA",yes,none,high
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","10-DEMA first touch after run-up (ABB)",swing,NSE cash,1-2 weeks,10-DEMA bounce,7300,7600,minor profit booking only,"daily OHLC, 10 EMA",yes,none,high
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Post-breakout day-2 traction long (Paras Defence)",swing,NSE cash,1-2 weeks,~1548,1500,1620,"2 days traction after breakout, volume ok",daily OHLCV,yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Bullish reversal with staged targets (CG Power)",swing,NSE cash,days,820-822,810,"840 / 855-858",none,daily,yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Momentum-indicator positive crossover (CarTrade)",swing,NSE cash,weeks,~2691,2575,2970,indicator not given,daily,partly,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Small rounding bottom on daily (Siemens Energy)",swing,NSE cash,weeks,~3418,3270,3730,rounding bottom,daily,partly,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Daily + weekly breakout (Pidilite)",swing,NSE cash,weeks,breakout CMP (number not given),~1570,1680,breakout on both timeframes,daily + weekly,yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","BEML return to upper range",swing,NSE cash,days,~2470,2420,2570,none,daily,yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Morning OI addition by ~10:00 + morning-high break -> intraday long (Eternal)",intraday,NSE F&O stocks,intraday,morning-high break,day low (402-403),418,OI addition by 10:00,"intraday OI, price",yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Avoid longs into govt OFS window (SAIL 3.5% + 3.5% green shoe, -5% day)",other,NSE PSU,OFS days,number not given,number not given,number not given,OFS size,"OFS calendar, prices",yes,none,medium
Packet_2026-12-14_06,trzdlyLm2Yk,"Market Expert Outlook With Vikas Khemani & Shrikant Chouhan  | 10 Ke Damdar Trades | Trading Stocks","Normal-year Nifty return ~= earnings growth ~15%",investing,Nifty,1 year,not applicable,not applicable,not applicable,none,"Nifty EPS growth, returns",yes,CLAIM 15%,medium
```

ALL VIDEOS DONE: 34
