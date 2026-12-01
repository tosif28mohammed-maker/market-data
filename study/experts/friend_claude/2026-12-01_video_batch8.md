# Batch 8 of 9: Extraction Results

Source: Batch_08_of_09.txt (9 transcripts). Processed 2026-11-29.

Input quality notes (read before testing):
- Files uli9Dh5sM0Q, vLLpzE31JTk, 1VC4j2aYINQ and 4UJ0GktXJjU have no title/channel header in the file. Titles below for these are descriptive placeholders; channel is inferred from the speaker only where the transcript makes it clear.
- 1VC4j2aYINQ (Video 5) stops at 2:14 in mid-sentence. The strike selection, stop-loss and exit part of that setup is missing.
- vLLpzE31JTk (Video 2) and 4UJ0GktXJjU (Video 8) have small caption gaps (missing time stamps).
- Rule IDs (R1.1, R7.2 ...) are used in the Top 10 list. Percentages marked "derived" were calculated from the speaker's own numbers, not stated by the speaker.

---

### Video 1: Groww stock analysis with six GARP filters (title not in file) | CA Rachana Ranade (channel not in file; speaker introduces herself) | https://www.youtube.com/watch?v=uli9Dh5sM0Q
Useful: PARTLY (one fully numeric stock screen plus one market-structure claim about expiry settlement; the rest is Groww-specific results data)

**A. Detailed notes**
1. Screen concept is GARP (growth at reasonable price). "Hundreds of stocks" were run through six filters; only 8 survived, and only one of the 8 is a large cap (Groww).
2. Filter 1: sales growth > 15%. Filter 2: profit growth > 15%. The period used (YoY quarter, TTM, multi-year CAGR) is not given.
3. Filter 3: PEG (P/E divided by growth). Ideal is up to 1; above 1 the stock "keeps moving to the expensive side"; borderline 1.1 to 1.2 accepted, so the filter used is PEG < 1.2. Which growth rate goes into PEG: not given.
4. Filter 4: FII holding changed by at least 1% quarter on quarter. Filter 5: DII holding changed by at least 1% QoQ. Context means an increase. Whether 1% is percentage points or relative change: not given.
5. Filter 6: market cap at least Rs 10,000 crore (to remove penny stocks).
6. Groww shareholding: FII 6.89% (June 2026) rose to 10.9% (next quarter); DII 10.08% rose to 12.73%.
7. Revenue split (Q2 FY27): equity F&O brokerage 44.8%; stocks (brokerage, pledge charges, DP charges) 17.4%; MTF interest 10.1%; float income (interest on idle client cash, delayed-payment charges) 8.4%; commodity derivatives brokerage 6.2%; personal loans + loan against shares 5.9%; other operating income (IPO application income, wealth products) 4.8%; other income (treasury in FDs/bonds) 2.5%.
8. F&O share of revenue: 56.9% one year ago, 51.9% previous quarter, 44.8% now. Speaker then says "51.9% to 44.3%, almost a 14.3% QoQ drop" (44.3 vs 44.8 conflict, transcript may be wrong; derived relative drop using 44.8 is 13.7%).
9. Management blames the drop on "cash", most likely CAS = closing auction session used for expiry settlement (transcript may be wrong). Claim: under CAS the last 1-minute candle on expiry became a big green or big red candle and F&O positions "went haywire"; many traders complained.
10. SEBI circular dated 15 October (year implied 2026): from 7 December 2026, expiry settlement goes back to the earlier last-30-minutes VWAP method. Management expects F&O volumes to "normalize, not jump". Speaker says the hit was industry wide for derivative-heavy brokers.
11. Q2 FY27 QoQ: total income -0.5%, EBITDA -0.2%, PAT -1.4%, PAT margin down 0.4 points.
12. Q2 FY27 YoY: total income +44%, EBITDA +60%, PAT +54%, PAT margin 44% to 47% (+300 bps).
13. Market share YoY: equity derivatives 8.6% to 11%; stock trading 12.9% to 15.4%; MTF lending 1.6% to 2.7%; mutual funds 13.1% to 14.8%. Speaker treats rising market share alongside revenue/profit growth as an extra positive signal.
14. New businesses: "915" separate active-trader platform (not a meaningful contributor yet); US stocks (beta, no launch date fixed); Wealth through a separate "W" app for HNIs (PMS, AIF, insurance), built on Fisdom, acquired October 2025 at a $150 million valuation, integration completed this quarter; MF Prime (paid guidance, sells regular plans; management calls it one of the fastest-growing wealth products).

**B. Rules**
1. **R1.1** Rule: Shortlist stocks with sales growth > 15%, profit growth > 15%, PEG < 1.2, FII holding up at least 1% QoQ, DII holding up at least 1% QoQ and market cap at least Rs 10,000 crore.
   - Type: investing
   - Market: Indian listed stocks (all sectors)
   - Timeframe: quarterly (after results and shareholding pattern are published)
   - Entry: buy / add to watchlist when a stock passes all six filters
   - Stop: not given
   - Exit/Target: not given (dropping out of the screen as exit is not stated)
   - Conditions/filters: growth period not given; PEG ideal up to 1, borderline 1.1 to 1.2 accepted; "1%" holding change may be points or relative (not given)
   - Data needed to test: fundamentals (quarterly sales, PAT, P/E, EPS growth), quarterly shareholding pattern (FII/DII), market cap, daily OHLC
   - Testable on history: partly (needs point-in-time fundamentals and shareholding history)
   - Speaker's claim: only 8 of "hundreds" of stocks passed; only 1 large cap (Groww)
   - Clarity: high
2. **R1.2** Rule: Prefer companies whose revenue/profit growth comes with rising YoY market share in their core segments (add-on to R1.1).
   - Type: investing
   - Market: Indian listed stocks (example: broker Groww)
   - Timeframe: yearly / quarterly
   - Entry: number not given (qualitative add-on filter)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: market share up YoY (Groww example: equity derivatives 8.6% to 11%, stocks 12.9% to 15.4%, MTF 1.6% to 2.7%, MF 13.1% to 14.8%)
   - Data needed to test: fundamentals + industry market-share data
   - Testable on history: partly (market-share history is hard to get for most sectors)
   - Speaker's claim: none beyond "encouraging sign"
   - Clarity: medium
3. **R1.3** Rule: During the closing-auction (CAS) expiry-settlement regime, expect a large last-1-minute candle on index F&O expiry days; do not hold expiring positions into the final minute; expect normal closes again after the switch back to 30-minute VWAP on 7 Dec 2026.
   - Type: options
   - Market: index F&O (Nifty/Sensex expiries implied; stock F&O not specified)
   - Timeframe: 1-minute, expiry day close
   - Entry: n/a (risk rule)
   - Stop: n/a
   - Exit/Target: exit expiring positions before the last minute (implied by the claim, not stated as an instruction)
   - Conditions/filters: only during CAS regime (start date not given; end 7 Dec 2026 per SEBI circular of 15 Oct)
   - Data needed to test: 1-minute index/futures data on expiry days; CAS start date
   - Testable on history: yes (once CAS start date is known; natural before/after experiment)
   - Speaker's claim: under CAS the last 1-minute candle on expiry was a big green or big red candle; caused Groww's F&O revenue share to fall from 51.9% to 44.8% QoQ
   - Clarity: medium

**C. Forecasts / claims to track** (video date not given; content is after SEBI's 15 Oct 2026 circular and Groww's Q2 FY27 results, so roughly late Oct to Nov 2026)
- SEBI reverts expiry settlement from closing auction to 30-minute VWAP effective 7 Dec 2026.
- Groww management: F&O trading volumes will "normalize, not jump" after 7 Dec 2026. Track Groww's F&O revenue share in Q3/Q4 FY27 vs 44.8%, and NSE F&O premium turnover.
- Groww passes all six GARP filters at the time of the video. Track its return vs Nifty 500 from the video date.
- Groww US stocks product: no launch date given.

**D. Comment**
The screen is unusual in combining growth/PEG with both FII and DII buying in the same quarter, which is easy to code if point-in-time shareholding data exists. Weakness: the growth period and the PEG growth input are not defined, and a 1% holding change on a recently listed stock can be driven by lock-in expiries or index inclusion rather than conviction. The CAS claim is the most testable part: compare last-minute expiry candles before, during and after the CAS period.

---

### Video 2: Specialized Investment Funds (SIF) explained, now live on Dhan (title not in file) | channel not in file (content promotes Dhan) | https://www.youtube.com/watch?v=vLLpzE31JTk
Useful: NO (product explainer/promotion for Dhan's SIF section; only facts are PMS minimum Rs 50 lakh, 30+ SIF schemes listed, and the idea that SIF equity long-short funds can short via derivatives; no testable rule)

---

### Video 3: GTA 6 Launch: Which Stocks Could Benefit? | Groww | https://www.youtube.com/watch?v=w7ZkMNfK1FQ
Useful: PARTLY (event-driven theme with named stocks; no entry/exit given)

**A. Detailed notes**
1. GTA is made by Rockstar Games; parent is US-listed Take-Two Interactive (also publishes NBA 2K and WWE 2K).
2. Take-Two FY26 (April 2025 to March 2026): sales $6.66 billion, yet a loss of $298 million.
3. FY25 loss $4.84 billion (transcript may be wrong; verify against filings). Main reason given: writing down the accounting value of acquired companies (impairments).
4. Management guidance FY27: company-wide net bookings $8 to 8.2 billion, 19% to 22% above FY26.
5. Indian links: Nazara Technologies (its Sportskeeda platform may get more traffic from GTA coverage); Creative Newtech (distributes Razer and PlayStation-compatible earbuds); Rashi Peripherals (distributes Nvidia, AMD and Logitech products).
6. GTA 6 is currently on PlayStation and Xbox only; a future PC version could lift gaming hardware demand (benefits hardware distributors).
7. Launch date: "already launched" at time of video; exact date not given.

**B. Rules**
1. **R3.1** Rule: Around the GTA 6 launch, watch Take-Two (US), Nazara Technologies, Creative Newtech and Rashi Peripherals as potential beneficiaries.
   - Type: swing / positional (event)
   - Market: Take-Two Interactive (US); Nazara Technologies, Creative Newtech, Rashi Peripherals (India)
   - Timeframe: days to months around launch (not given)
   - Entry: not given
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: GTA 6 launch date (not given in video)
   - Data needed to test: daily OHLC, event date (news)
   - Testable on history: partly (event study once launch date is fixed)
   - Speaker's claim: these companies "could benefit"; Take-Two guides FY27 net bookings $8 to 8.2 billion (+19% to 22%)
   - Clarity: low
2. **R3.2** Rule: When a PC version of GTA 6 is announced/released, expect higher gaming hardware demand, positive for hardware distributors Rashi Peripherals and Creative Newtech.
   - Type: swing / positional (event)
   - Market: Rashi Peripherals, Creative Newtech (India)
   - Timeframe: not given
   - Entry: on PC-version announcement/release (date not given)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: none given
   - Data needed to test: daily OHLC, news (PC release date), company revenue
   - Testable on history: partly (only after the event happens)
   - Speaker's claim: PC version "could increase" gaming hardware demand
   - Clarity: low

**C. Forecasts / claims to track** (video date not given; after GTA 6 launch and Take-Two FY26 results, so likely 2026)
- Take-Two FY27 (April 2026 to March 2027) net bookings $8.0 to 8.2 billion, +19% to 22% vs FY26 (management guidance).
- Nazara (Sportskeeda traffic), Creative Newtech and Rashi Peripherals may benefit from GTA 6.
- A future PC version could raise gaming hardware demand.

**D. Comment**
Pure narrative piece; the Indian links are second-order (traffic and distribution) and probably too small to show up in revenue. The cleanest test is an event study on Take-Two around launch and around the PC-version announcement. Check the FY25 loss figure, it looks like a transcription swap.

---

### Video 4: This Sector is a MultiBagger in India !!!! #Face2Face with Mr. Priyam Shah. | Trading & Investing 1M+ | https://www.youtube.com/watch?v=0H8wezRPA3c
Useful: PARTLY (detailed sector thesis and stock-selection checklist for aerospace suppliers; few price rules)

**A. Detailed notes**
1. Thesis: commercial aerospace became a "structural opportunity" after COVID; 8 to 10 years ago it was not a meaningful profit pool for Indian listed companies. Claim: profit opportunities could grow 10x to 20x over the next one to two decades.
2. India aerospace = civil + defence. Defence deals (Rafale, C-130J, Apache) carry offset clauses: the foreign vendor must invest about 25% to 35% of contract value in India (technology transfer, buying from Indian suppliers, R&D). This built India's precision manufacturing base. In many aerospace parts even a 1-micron deviation is not acceptable.
3. Indian auto-component makers are moving their casting, forging and machining skills into aerospace.
4. Proposal for India's first C-130 assembly line: Tata makes many parts; about 500 Indian companies would join the supply chain. Defence and civil supply chains overlap, so trust earned in defence can carry into civil.
5. Three ways to invest: (a) aircraft OEM supply chain, (b) airlines, (c) MRO (maintenance, repair, overhaul).
6. China's COMAC has its own aircraft; IP-protection concerns push global firms to build supply chains outside China.
7. Boeing + Airbus combined annual revenue about $160 to 170 billion. India's share of their global component sourcing is only about 1% to 2%.
8. Aircraft makers: Boeing, Airbus, COMAC (China), Embraer (Brazil).
9. Engine = about 25% of aircraft price (later stated as 20% to 35%). Engine OEMs earn mainly on 15 to 25 years of maintenance/repair contracts (razor-and-blade model).
10. Tier structure: Tier-2/Tier-3 make propulsion and other components (India is mostly here, mainly Tier-3, a few moving to Tier-2); Tier-4 = raw materials (titanium, nickel, superalloys).
11. Supplier approval is long: first article inspection, technical and financial checks. Dynamatic Technologies took about 17 years to get its first order. Once approved, relationships last long.
12. Demand drivers: rising income shifts travel to air; replacement demand after about 20 to 25 years of aircraft life.
13. After COVID, demand came back fast but supply chains did not. In 2025 passenger numbers and capacity utilization were above 2019 levels. When capacity utilization reaches about 85% or more, the industry has to raise production.
14. About 49,000 new aircraft needed over the next ~20 years; Boeing/Airbus capacity cannot meet it, which creates room for Indian suppliers.
15. Order backlog about 15,000 aircraft; new orders today deliver after 2035. Claim: Boeing and Airbus have almost stopped taking new orders. Long work visibility for current suppliers.
16. Workforce: many experienced machinists in Europe and the US retire in the next 8 to 12 years; youth less interested in blue-collar work; India has a young workforce.
17. Russia-Ukraine war and sanctions disrupted titanium supply (used in engines, airframe, landing gear). Normalizing takes years. Firms are seeking non-Russian titanium; some Indian companies are developing local titanium supply.
18. Europe: higher labour and energy costs made forging/casting costlier; some suppliers stuck on fixed-price contracts while raw material costs rose, squeezing margins; closed capacity is hard to restart.
19. MRO also short of trained workers. Airlines often use sale-and-leaseback.
20. Spirit AeroSystems case: Boeing had spun it off to keep its own chain light; after 737 MAX incidents output fell, Spirit piled up inventory and got into financial trouble; Boeing had to buy it back / fund it. Lesson: scale does not guarantee profit; position in the chain and timing matter.
21. Asia's share of global aerospace sourcing rose from about 5% to about 13%; Europe and North America shares fell; shift likely to continue (cost, demographics).
22. Airbus and Boeing have signalled they want to at least double sourcing from India by 2030. Risk: Indian suppliers becoming too dependent on a few large OEM customers.
23. Much of the Indian aerospace supply business is in unlisted companies; some may list in coming years.
24. Azad Engineering: promoter Rakesh left school after 10th, worked on shop floors, started in 2008 with one CNC machine. Key product: airfoils (rotating engine blades), harder than static parts. Some engine sections reach about 1,500 degrees. Was a cold-section supplier; now building hot-section capability, including single-crystal blades (temperature above the crystal's melting point; needs deep material science; very few firms globally).
25. PTC Industries mentioned (no details given).
26. Azad also serves energy, oil and gas. Customers include Honeywell, GE, Mitsubishi, Siemens. Qualifying one component takes 36 to 48 months; Azad has qualified about 1,400 components. Got certification early but the first aerospace order took about 9 years; entered aerospace using energy-customer relationships.
27. Azad's share of its customers' total spend is about 1%; company believes it can reach 2% or 5% in the next 4 to 5 years.
28. Revenue grew fast since FY2021; better capacity use gave operating leverage. Industry needs high inventory (long approvals), so cash flow can lag profit; fast growth needs outside capital.
29. After listing, Azad's old factory ran near full capacity; new factory could multiply size; order book kept growing before new capacity came. Limited domestic competition in some products; globally cost-competitive. Market gives a high valuation; investor must check how much future growth is already priced in.
30. Growth-investor checklist given: visibility for the next 5 years, capacity expansion, entry into new products. Hot-section products give better realization per piece.
31. Azad built India's first indigenous turbojet engine, about 350 kg thrust class, for small UAVs, drones and anti-ship missiles (not for commercial aircraft).
32. Process chain: raw material, forging, 5-axis CNC machining, drilling, special coating. Titanium alloys partly imported. Acquisitions done for heat treatment, coating and more in-house control.
33. Azad compared with a large US aerospace company (name not given) to argue such businesses get high valuations in developed markets.
34. Management usually guides 25% to 30% growth and has beaten its own guidance several times; the new factory started on time; turbojet project progressing.
35. Today most of Azad's revenue is energy/oil and gas; aerospace share is small but expected to grow; market may value aerospace components higher.

**B. Rules**
1. **R4.1** Rule: Hold a basket of Indian listed civil-aerospace supply-chain companies (Tier-2/3 component makers such as Azad Engineering, PTC Industries, Dynamatic Technologies, plus auto-component makers entering aerospace) as a multi-year structural theme.
   - Type: investing
   - Market: Indian aerospace/defence component stocks
   - Timeframe: multi-year (next 1 to 2 decades)
   - Entry: not given
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: 5-year growth visibility, capacity expansion, new product entry, growing order book; check how much growth is priced in (no valuation number given)
   - Data needed to test: daily OHLC of basket vs Nifty 500, fundamentals
   - Testable on history: partly (short listed history for several names, survivorship bias)
   - Speaker's claim: profit opportunities could grow 10x to 20x over the next 1 to 2 decades; Boeing/Airbus to at least double India sourcing by 2030
   - Clarity: medium
2. **R4.2** Rule: Rank aerospace suppliers on: share of customer wallet and its expected rise (Azad ~1%, target 2% to 5% in 4 to 5 years), number of qualified components (Azad ~1,400; 36 to 48 months each), management beating its own growth guidance (Azad guides 25% to 30%), existing plant near full capacity with new capacity coming, and move into higher-value products (hot-section blades).
   - Type: investing
   - Market: Indian aerospace component stocks
   - Timeframe: yearly review
   - Entry: number not given (ranking / checklist)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: as in rule line; valuation cut-off not given
   - Data needed to test: fundamentals, guidance history (news), capacity data
   - Testable on history: partly (guidance-beat history can be built from results; wallet share data not public)
   - Speaker's claim: Azad has beaten its 25% to 30% guidance several times
   - Clarity: medium
3. **R4.3** Rule: When global airline capacity utilization (load factor) is at about 85% or higher, treat it as a signal that aircraft production must rise, bullish for the aerospace supply chain.
   - Type: macro
   - Market: aerospace supplier stocks (India and global)
   - Timeframe: monthly
   - Entry: load factor crosses about 85% (exact measure not given)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: speaker notes 2025 passengers and utilization above 2019 levels
   - Data needed to test: monthly global load factor (IATA), monthly prices of aerospace supplier stocks / index
   - Testable on history: partly (macro data available; listed Indian names have short history; can test on global aerospace stocks)
   - Speaker's claim: at ~85%+ utilization the industry has to raise production
   - Clarity: medium
4. **R4.4** Rule: Large foreign defence purchases by India (Rafale, C-130J, Apache type) carry 25% to 35% offset obligations, so Indian precision-manufacturing suppliers benefit after such deals.
   - Type: macro / positional (event)
   - Market: Indian defence/aerospace precision manufacturers (Tata group units, ~500 supplier firms; listed names not specified)
   - Timeframe: months to years after deal signing
   - Entry: on deal signing/announcement (dates not given)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: offset clause present
   - Data needed to test: daily OHLC, news (deal dates)
   - Testable on history: partly (event study on deal dates)
   - Speaker's claim: offset is about 25% to 35% of contract value
   - Clarity: medium

**C. Forecasts / claims to track** (video date not given)
- Boeing and Airbus to at least double their India sourcing by 2030 (company signals).
- About 49,000 new aircraft needed over ~20 years; backlog ~15,000 aircraft; new orders deliver after 2035.
- Azad Engineering wallet share from ~1% to 2% to 5% in the next 4 to 5 years.
- Azad Engineering growth guidance 25% to 30%; history of beating it.
- Asia's share of global aerospace sourcing (now ~13%, from ~5%) to keep rising.
- Sector profit pool could grow 10x to 20x in the next one to two decades.

**D. Comment**
Strong qualitative thesis but almost no price rules; the only numeric trigger is the ~85% capacity-utilization threshold, which is worth testing against global aerospace supplier returns. The supply-side argument (backlog, titanium, retiring machinists) cuts both ways: Indian suppliers also face raw-material import dependence and long qualification cycles (9 to 17 years to first order). Valuation discipline is mentioned but no number is given, so the "priced in" risk is untestable as stated.

---

### Video 5: Intraday index option selling with ADX (title not in file) | channel not in file | https://www.youtube.com/watch?v=1VC4j2aYINQ
Useful: PARTLY (clear filter and timing; transcript ends at 2:14, so strike/stop/exit are missing)

**A. Detailed notes**
1. Time-of-day map (cricket analogy): 9:15 to 9:45 / around 10:00 is the "power play", market spikes and swings a lot; only enter then if risk appetite is very high.
2. Around 10:30 / 11:00 to about 1:00 / 1:30 pm the market calms down ("mature players"), until Europe fully opens. On expiry days the timing shifts somewhat (amount not given).
3. Option-selling setup applies to any index: Nifty, BankNifty, Sensex, Midcap Nifty, FinNifty; expiry or non-expiry day does not matter.
4. Condition: no trend / no momentum in the market.
5. "No momentum" = ADX falling. Check on 10-minute or 15-minute candles.
6. Better if ADX is below 20.
7. Example (previous day, 15-min chart): ADX started falling from the 11:15 candle; from there to end of day the index made no move; this was the "money-making period" for option sellers.
8. Timing: "around 11:00, between 10:30 and 11:00, if this happens..." (transcript cuts off here).
9. ADX period: not given. Strike / structure (straddle, strangle, which strikes): not given. Stop-loss: not given. Exit: not given (example implies holding to end of day).

**B. Rules**
1. **R5.1** Rule: Sell index options when ADX on the 10-min or 15-min chart is falling (preferably below 20) around 10:30 to 11:00 or later, and hold while the index stays rangebound (example held to end of day).
   - Type: options (intraday)
   - Market: Nifty, BankNifty, Sensex, Midcap Nifty, FinNifty
   - Timeframe: 10-min or 15-min candles
   - Entry: ADX turning down (and ideally < 20) from about 10:30 to 11:00 onward
   - Stop: not given (transcript cut off)
   - Exit/Target: not given; example implies end of day
   - Conditions/filters: works on expiry and non-expiry days; strike selection not given; ADX period not given
   - Data needed to test: 15-min index OHLC (ADX), options chain / option prices
   - Testable on history: partly (ADX filter fully testable; option P&L needs historical options data; proxy = index range from signal to close vs normal days)
   - Speaker's claim: on the example day ADX began falling at the 11:15 candle and the index did not move until close
   - Clarity: medium
2. **R5.2** Rule: Intraday volatility is highest from 9:15 to about 9:45/10:00 and lowest from about 10:30/11:00 to 1:00/1:30 pm (until Europe opens); avoid entries in the first window unless risk appetite is high.
   - Type: intraday
   - Market: Indian indices (Nifty, BankNifty, Sensex etc.)
   - Timeframe: 5-min / 15-min, time of day
   - Entry: n/a (timing filter)
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: expiry days shift timings (amount not given)
   - Data needed to test: 5-min index OHLC
   - Testable on history: yes (average absolute return / range per time bucket)
   - Speaker's claim: market "dances and spikes" in the first window and stays calm in the midday window
   - Clarity: medium

**C. Forecasts / claims to track**
- None (no dated forecast).

**D. Comment**
Falling ADX below 20 as a midday theta filter is a clean, codeable condition, and combining it with a time window is better than selling blindly. Weakness: ADX is lagging, so a falling ADX often comes right before a range expansion; without a stop and strike rule the risk side is undefined. Re-pull the full transcript to get the missing half.

---

### Video 6: Confusing Mutual Fund Schemes explained | Finology Academy of Mutual Funds Ep 3 | Pranjal Kamra | https://www.youtube.com/watch?v=37QfSHokop4
Useful: PARTLY (mostly basics; a few cost numbers that can be checked)

**A. Detailed notes**
1. Fund name parts: AMC, category (flexi cap, large cap, mid cap...), plan (direct/regular), option (growth/IDCW). Example used: Parag Parikh Flexi Cap Direct Growth.
2. Regular plan = bought through a distributor (bank, independent distributor, boutique firm) who gets a commission from your money. Commission mostly under 1%; "around 7.8" (likely 0.7 to 0.8%, transcript may be wrong), at most about 1% in regular equity/hybrid; much lower in debt and index funds. AMC keeps about 1% for its expenses and profit.
3. TER cap stated as 2.1% (as stated; actual SEBI cap depends on fund size slab). Of Rs 100, about Rs 98 gets invested in a regular plan (transcript also says "almost 90", likely 98, transcript may be wrong); in a direct plan about Rs 99, so about 1% more money compounds.
4. Direct plan = no distributor; through AMC website or apps. Clear advantage of about 1% per year.
5. Who should use regular: people who need hand-holding in panics (e.g. distributor suggests loan against MF units instead of redeeming for a short-term need).
6. Alternative: SEBI Registered Investment Advisers (fee-only); they can only recommend direct plans, cannot take commission.
7. Conflict risk: a distributor may push a fund paying higher commission, example 0.8% vs 1.1% (0.3% higher). Check distributor's track record, interviews, philosophy.
8. Advisor vs distributor cost example: fixed-fee advisor charges Rs 25,000; on a large corpus (amount missing in transcript) this is reasonable; on a Rs 5 lakh corpus it is 5%, not viable. Distributor at 1%: Rs 5 lakh corpus = Rs 5,000 per year. Some advisors charge 1% of assets under advice, so cost is equal. (Break-even for Rs 25,000 vs 1% = Rs 25 lakh corpus: derived, not stated.)
9. Growth vs IDCW (Income Distribution cum Capital Withdrawal): growth option reinvests (dividend not claimed, tax-efficient); better for most people in working years. IDCW pays out, taxable; suits retirees with a large corpus wanting regular income and no other major income.
10. TER = base expense ratio + taxes/other charges. Covers RTA, custodian, staff, research, marketing. Between two very similar funds, the one with lower TER is one deciding factor.
11. Exit load: most equity funds charge 1% if redeemed within 1 year; liquid funds about a week or none. Parag Parikh Flexi Cap example: 2% within 1 year, 1% within 2 years (as stated; may have changed). Speaker has not seen any equity fund charge exit load beyond 2 years.
12. KYC: paperless; live video verification, address proof, Aadhaar, PAN; age 18+; account active in 2 to 4 days. Account opening free or Rs 100 / 200 / 400 one-time.
13. Redemption: sell in the first half of the day, money next working day; second half, the day after.
14. Most SIPs can start from Rs 1,000 per month. No lock-in commitment except exit load.

**B. Rules**
1. **R6.1** Rule: Choose the direct plan over the regular plan of the same scheme; expected gain about 1% per year (distributor commission ~0.7% to 1%).
   - Type: investing
   - Market: Indian mutual funds (equity, hybrid; smaller gap in debt/index)
   - Timeframe: long term (years)
   - Entry: any; same scheme, direct plan
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: for investors who can manage their own fund choice and emotions
   - Data needed to test: daily NAV of direct and regular plans of the same schemes
   - Testable on history: yes
   - Speaker's claim: about Rs 99 vs Rs 98 of every Rs 100 invested; commission mostly under 1%
   - Clarity: high
2. **R6.2** Rule: Between two very similar funds (same category and style), prefer the one with the lower TER.
   - Type: investing
   - Market: Indian mutual funds
   - Timeframe: long term
   - Entry: at fund selection
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: funds must be "very similar"; TER cap stated 2.1%
   - Data needed to test: NAV history, TER history by fund
   - Testable on history: yes (does lower TER predict higher category-relative returns)
   - Speaker's claim: lower TER is one valid tie-breaker
   - Clarity: medium
3. **R6.3** Rule: Hold equity funds past the exit-load window: most funds charge 1% if redeemed within 1 year (PPFAS Flexi Cap example 2% within 1 year, 1% within 2 years); liquid funds about 1 week or none.
   - Type: investing
   - Market: Indian mutual funds
   - Timeframe: 1 to 2 years minimum for equity
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: redeem after exit-load period
   - Conditions/filters: check each fund's exit-load schedule
   - Data needed to test: fund exit-load schedules, NAV
   - Testable on history: yes (cost arithmetic)
   - Speaker's claim: no equity fund he has seen charges exit load beyond 2 years
   - Clarity: high
4. **R6.4** Rule: Compare a fixed-fee advisor (example Rs 25,000) with a distributor's ~1% of corpus: at a Rs 5 lakh corpus the fixed fee is 5% and not viable; for large corpuses the fixed fee is cheaper; asset-based advisors at 1% cost the same as a distributor.
   - Type: other
   - Market: Indian mutual fund investors
   - Timeframe: yearly cost
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: break-even Rs 25 lakh corpus (derived by analyst, not stated)
   - Data needed to test: none from markets (arithmetic only)
   - Testable on history: no
   - Speaker's claim: Rs 25,000 on Rs 5 lakh = 5%, cannot be justified
   - Clarity: medium

**C. Forecasts / claims to track**
- None (no dated forecast).

**D. Comment**
Basic but the direct-vs-regular gap is directly measurable from NAV data and is a useful sanity check (~0.5% to 1%+ per year). Some numbers in the transcript are garbled (7.8, 90, missing corpus amount) and the 2.1% TER cap and PPFAS exit load may be outdated; verify against current SEBI rules and scheme documents.

---

### Video 7: 5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa | 5paisa | https://www.youtube.com/watch?v=48CUlVx0Z5U
Useful: YES (five fully specified swing trades with entry, stop, target, holding period and the technical reason for each)

**A. Detailed notes**
1. Five momentum picks for Thursday (19 Nov 2026 is a Thursday) for short-term traders; holding period 7 to 10 days.
2. Cipla: buy near 1417, stop 1375, target 1525. Reason: strong rebound from its EMA cluster with above-average volume; RSI moving above 60; relative strength turning higher. (Derived: risk 2.96%, reward 7.62%, R:R 2.57.)
3. GAIL India: buy near 190, stop 180, target 205. Reason: trading at fresh highs above Rs 190 after a tight consolidation above its rising 20-day EMA; RSI near 70; relative strength positive. (Derived: risk 5.26%, reward 7.89%, R:R 1.5.)
4. HDFC Bank: buy 808.15, stop 755, target 875. Reason: consolidating near recent highs above the Rs 800 zone after a sharp reversal from the 200-day EMA; RSI near 70; relative strength positive. (Derived: risk 6.58%, reward 8.27%, R:R 1.26.)
5. Sun Pharmaceutical: buy 1871.5, stop 1790, target 2025. Reason: consolidating above the Rs 1790 breakout zone with all key EMAs reclaimed, bullish structure; RSI near 61, momentum gradually improving. (Derived: risk 4.35%, reward 8.20%, R:R 1.88.)
6. State Bank of India: buy 1135, stop 1070, target 1200. Reason: extending rally to fresh multi-month highs above Rs 1130 on heavy volume; steeply rising EMAs; RSI near 79; relative strength surging to new highs. (Derived: risk 5.73%, reward 5.73%, R:R 1.0.)
7. EMA lengths not given except 20-day and 200-day; RSI period not given; relative-strength benchmark not given; "above-average volume" lookback not given.

**B. Rules**
1. **R7.1** Rule: Buy a stock that rebounds strongly from its EMA cluster on above-average volume with RSI above 60 and relative strength turning up; hold 7 to 10 days with a stop ~3% below and target ~7.6% above (Cipla template).
   - Type: swing
   - Market: Indian large-cap stocks (example Cipla)
   - Timeframe: daily
   - Entry: close/next open after rebound bar from EMA cluster (example buy near 1417)
   - Stop: below the EMA cluster (example 1375, derived 2.96% below entry)
   - Exit/Target: example 1525 (derived +7.62%) or time exit at 7 to 10 days
   - Conditions/filters: volume above average (lookback not given); RSI > 60 (period not given); RS vs benchmark turning higher (benchmark not given); EMA lengths of the "cluster" not given
   - Data needed to test: daily OHLC + volume, benchmark index
   - Testable on history: yes
   - Speaker's claim: momentum trade for 7 to 10 days
   - Clarity: medium
2. **R7.2** Rule: Buy a breakout to fresh highs that follows a tight consolidation above a rising 20-day EMA, with RSI near 70 and positive relative strength; hold 7 to 10 days (GAIL template: stop ~5.3% below, target ~7.9% above).
   - Type: swing
   - Market: Indian stocks (example GAIL India)
   - Timeframe: daily
   - Entry: price at fresh high above consolidation (example near 190)
   - Stop: example 180 (derived 5.26% below; roughly the consolidation base)
   - Exit/Target: example 205 (derived +7.89%) or time exit at 7 to 10 days
   - Conditions/filters: 20-day EMA rising; price above 20 EMA during consolidation; RSI near 70; RS positive; "tight" consolidation width not given
   - Data needed to test: daily OHLC + volume, benchmark index
   - Testable on history: yes
   - Speaker's claim: none beyond the call
   - Clarity: high
3. **R7.3** Rule: After a sharp reversal up from the 200-day EMA, buy when the stock consolidates near recent highs (above a round-number zone) with RSI near 70 and positive RS; hold 7 to 10 days (HDFC Bank template: stop ~6.6% below, target ~8.3% above).
   - Type: swing
   - Market: Indian large caps (example HDFC Bank)
   - Timeframe: daily
   - Entry: example 808.15 while consolidating above Rs 800 zone
   - Stop: example 755 (derived 6.58% below)
   - Exit/Target: example 875 (derived +8.27%) or time exit at 7 to 10 days
   - Conditions/filters: prior touch/reversal from 200-day EMA; consolidation near recent highs; RSI near 70; RS positive
   - Data needed to test: daily OHLC, benchmark index
   - Testable on history: yes
   - Speaker's claim: none beyond the call
   - Clarity: medium
4. **R7.4** Rule: Buy a stock consolidating just above a recent breakout zone after reclaiming all key EMAs, with RSI around 60 and improving momentum; stop at the breakout level; hold 7 to 10 days (Sun Pharma template: stop ~4.4% below, target ~8.2% above).
   - Type: swing
   - Market: Indian stocks (example Sun Pharma)
   - Timeframe: daily
   - Entry: example 1871.5
   - Stop: breakout zone (example 1790, derived 4.35% below)
   - Exit/Target: example 2025 (derived +8.20%) or time exit at 7 to 10 days
   - Conditions/filters: price above all key EMAs (lengths not given); RSI ~61; momentum improving
   - Data needed to test: daily OHLC
   - Testable on history: yes
   - Speaker's claim: bullish structure maintained
   - Clarity: medium
5. **R7.5** Rule: Buy a stock extending to fresh multi-month highs on heavy volume with steeply rising EMAs, RSI near 79 and relative strength at new highs (no overbought filter); hold 7 to 10 days (SBI template: stop ~5.7% below, target ~5.7% above).
   - Type: swing
   - Market: Indian large caps (example SBI)
   - Timeframe: daily
   - Entry: example 1135, above Rs 1130 multi-month high
   - Stop: example 1070 (derived 5.73% below)
   - Exit/Target: example 1200 (derived +5.73%) or time exit at 7 to 10 days
   - Conditions/filters: heavy volume (multiple not given); EMAs rising steeply; RSI ~79; RS line at new highs; "multi-month" lookback not given
   - Data needed to test: daily OHLC + volume, benchmark index
   - Testable on history: yes
   - Speaker's claim: none beyond the call
   - Clarity: medium

**C. Forecasts / claims to track** (calls for Thursday 19 Nov 2026; check which of stop or target hits first within 10 trading days)
- Cipla: buy ~1417, SL 1375, target 1525.
- GAIL India: buy ~190, SL 180, target 205.
- HDFC Bank: buy 808.15, SL 755, target 875.
- Sun Pharma: buy 1871.5, SL 1790, target 2025.
- SBI: buy 1135, SL 1070, target 1200.

**D. Comment**
Most testable video in the batch: each call can be scored exactly, and the five reasons map to five codeable setups. Note the risk-reward varies widely (1.0 to 2.57) and two calls buy with RSI 70 to 79, so the "momentum, no overbought filter" idea is itself a hypothesis to test. Weakness: EMA lengths, RSI period and RS benchmark are not stated, so the generic versions need assumed parameters (try 14-period RSI, 20/50/200 EMA, Nifty 50 / Nifty 500 RS).

---

### Video 8: Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI (title not in file) | channel not in file (speaker Dr Priyanka, uses Dhan charts) | https://www.youtube.com/watch?v=4UJ0GktXJjU
Useful: YES (three codeable 15-min setups with explicit "when not to use" filters)

**A. Detailed notes**
1. Example chart: Nifty 50, 15-minute timeframe.
2. EMAs: 9 EMA (average of last 9 candles, follows price closely) and 21 EMA (further from price). In a trend, EMAs act as dynamic support (uptrend) or resistance (downtrend); pullbacks consolidate near the EMAs and then continue. Uptrend = continuous higher highs and higher lows.
3. Bullish crossover: 9 EMA crosses above 21 EMA from below; high probability of good upward momentum; keep the position while the bullish crossover holds; can carry as intraday or BTST.
4. Bearish crossover: 21 EMA crosses 9 EMA from above (9 EMA goes below 21); good downside likely.
5. Example: Nifty trend from 22,350 to 22,700 after a bullish crossover; other examples of bearish crossovers followed by falls.
6. Filter: crossover signals fail in sideways markets. Skip when price action is sideways (no HH-HL or LH-LL), and when the gap between the 9 and 21 EMA keeps shrinking and does not widen after the crossover (EMAs staying very close = choppy).
7. Supertrend (settings not given): green = bullish momentum, buyers active; red = bearish, sellers active.
8. Supertrend filter: the line should itself show a trend (sloping up or down). When the Supertrend line is flat/straight on your timeframe (15-min used), ignore the signal: market is sideways/consolidating, where intraday traders cannot make money.
9. RSI (period not given) on 15-min: oversold below 30, overbought above 70.
10. RSI buy: RSI spends some time below 30 and then moves back above 30 (or above 40); upside bounce likely. Example: two times RSI crossed above 30 from below and the index bounced.
11. RSI sell: RSI can stay above 70/80/90/100 for a long time while price keeps rising, so the level alone is not a sell. Sell/book profit when RSI, after staying in overbought for a while, comes down from it (strength weakening). Near 70 then turning down = profit-booking opportunity.
12. RSI should be avoided in trending markets (HH-HL, price above EMAs, bullish 9/21 crossover present). Use RSI only when price action is sideways.
13. Overall: combine leading (RSI) and lagging (EMA crossover, Supertrend) indicators; trending market use crossover/Supertrend; sideways market use RSI. Always confirm with price action.
14. Stop-loss and target: not given for any setup.

**B. Rules**
1. **R8.1** Rule: On the 15-min chart, go long when the 9 EMA crosses above the 21 EMA and short when it crosses below; hold while the crossover state lasts; skip signals when price is sideways or the EMA gap stays very small and does not widen after the cross.
   - Type: intraday (can extend to BTST)
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: on 9/21 EMA crossover candle close (bullish = long, bearish = short)
   - Stop: not given
   - Exit/Target: opposite crossover (implied by "position stays on while crossover continues")
   - Conditions/filters: trending price action (HH-HL / LH-LL); EMA gap must widen after crossover (threshold not given)
   - Data needed to test: 15-min OHLC
   - Testable on history: yes
   - Speaker's claim: captures large trends (Nifty 22,350 to 22,700 example); sideways markets give bad signals
   - Clarity: high
2. **R8.2** Rule: In an established 15-min uptrend (HH-HL, price above 9 and 21 EMA), buy pullbacks that consolidate near the 9/21 EMAs; in a downtrend, short pullbacks into the EMAs.
   - Type: intraday
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: pullback/consolidation touching 9 or 21 EMA in trend direction (trigger candle not given)
   - Stop: not given
   - Exit/Target: not given (until trend changes, implied)
   - Conditions/filters: trend must be intact (HH-HL or LH-LL)
   - Data needed to test: 15-min OHLC
   - Testable on history: yes
   - Speaker's claim: price consolidates near EMAs and resumes the trend while it lasts
   - Clarity: medium
3. **R8.3** Rule: Trade in the direction of the 15-min Supertrend colour (green long, red short) only when the Supertrend line is sloping; ignore signals while the line is flat.
   - Type: intraday
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: Supertrend colour flip with sloping line (settings not given)
   - Stop: not given (Supertrend line is the natural stop, not stated)
   - Exit/Target: not given (opposite colour implied)
   - Conditions/filters: flat Supertrend line = sideways = no trade (flatness threshold not given)
   - Data needed to test: 15-min OHLC
   - Testable on history: yes
   - Speaker's claim: flat Supertrend periods match sideways price action where intraday traders cannot profit
   - Clarity: medium
4. **R8.4** Rule: In a sideways market, buy when 15-min RSI has spent some time below 30 and then crosses back above 30 (or above 40).
   - Type: intraday
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: RSI cross back above 30 (alternative 40) after time below 30 (minimum time not given; RSI period not given)
   - Stop: not given
   - Exit/Target: not given (RSI near 70 turning down is the profit-booking cue per R8.5)
   - Conditions/filters: only when price action is sideways; avoid in trending markets
   - Data needed to test: 15-min OHLC
   - Testable on history: yes
   - Speaker's claim: example showed bounces after both RSI crosses above 30
   - Clarity: medium
5. **R8.5** Rule: In a sideways market, sell/short (or book long profits) when 15-min RSI turns down after staying in the overbought zone (above 70) for a while; never sell just because RSI is at 70/80/90.
   - Type: intraday
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: RSI comes down from above 70 (exact trigger level, e.g. cross below 70, not given)
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: sideways market only; RSI should have stayed overbought for some time (duration not given)
   - Data needed to test: 15-min OHLC
   - Testable on history: yes
   - Speaker's claim: RSI near 70 then turning down gives a profit-booking opportunity
   - Clarity: medium
6. **R8.6** Rule: Regime switch: if 15-min price is trending (HH-HL / LH-LL, above/below EMAs, crossover present) use EMA crossover and Supertrend and ignore RSI; if sideways, use RSI and ignore crossover/Supertrend.
   - Type: intraday
   - Market: Nifty 50 and stocks
   - Timeframe: 15-min
   - Entry: per R8.1/R8.3 in trends, per R8.4/R8.5 in ranges
   - Stop: not given
   - Exit/Target: not given
   - Conditions/filters: trend definition by swing structure (swing length not given)
   - Data needed to test: 15-min OHLC
   - Testable on history: yes (compare each indicator's results inside vs outside its regime)
   - Speaker's claim: combining leading and lagging indicators by regime avoids false signals
   - Clarity: medium

**C. Forecasts / claims to track**
- None (no dated forecast).

**D. Comment**
Standard indicators, but the explicit "when not to use" filters (EMA gap not widening, flat Supertrend, no RSI in trends) are the useful part and can each be quantified (e.g. EMA gap as % of price, Supertrend slope over N bars, ADX as regime proxy). Weakness: no stops, targets or settings, and "sideways" is only defined visually, so regime detection must be invented by the tester and results will depend heavily on that choice.

---

### Video 9: Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat. | Trading & Investing 1M+ | https://www.youtube.com/watch?v=9DRRaq00dfU
Useful: PARTLY (mostly about building an AI trading journal; several concrete risk, timing and filter rules are mentioned along the way)

**A. Detailed notes**
1. Journal loop: record, reflect, rewire (feedback loop). "Market rewards edge, not effort."
2. Workshop trader anecdote (name heard as "Botney Smith", later linked to Ashwin sir; transcript may be wrong): does not look at news while trading; trades about 15 minutes a day; trades from anywhere; all decisions made before the open, only execution during market.
3. Host (Vivek Bajaj) trades between 10 and 11 am. A garbled line says "my market time is from around 5:15 to 5:15 ... 80% of the effort that produces my results happens between 9 and 10" (likely 9:15 to 10:15, transcript may be wrong).
4. Pre-market preparation: what to execute, entry, where to trail stops, where to book profit, all decided before 9:15.
5. Relative strength use: after a trade, check whether other stocks in the same sector had better RS; use as next-day input. Fundamental score is only a reference; if very poor, treat the trade as purely technical.
6. Live MTM deliberately not shown; checked around 9:30 to 10:00 and again after 2:00 pm.
7. Stop-loss methods (checked end of day): (a) strict stop at "57" (likely 5% to 7%, transcript may be wrong), (b) when "the low of the five-day moving average breaks" (exact definition unclear), (c) time-based stop (duration not given).
8. Portfolio-level rules exist (exit when a certain amount is invested or a profit level is reached); numbers not given.
9. Position size: max 5% per position (example IndiGo at 9.4% flagged as a violation; example of intending 10% but usually taking 5%). Every position must have a stop.
10. Default stop if none set: 5% to 7% from entry.
11. Holdings examples: HDFC Bank held 41 days, stop not hit, stock not moving, rulebook says trim; he generally does not hold more than 7 to 8 days. Tata Motors trailing-stop example.
12. Trailing rulebook: initial stop 5%; at +5% profit (1R) move stop to breakeven; at 2R trail further (level not given). Alert example: profit up 5% or 7% shows "Book Profits" / start trimming.
13. Opening-time findings from his journal: Nikhil does not enter strategy trades before 9:30; more than 70% of trades taken before 9:30 failed to make a new high and move further (70% to 80% of journal records show this pattern). Host: start time set at 10:00 because most trades taken before 10 (cash market) were losers; but his profit booking (selling into strength) works best between 9:15 and 9:30.
14. Strategy review: sector allocation (e.g. largest position in EMS); strategy-wise P&L; example: if momentum has not worked for the last 3 months but pullback has, shift exposure after validating; can test a strategy for 3 months and review.
15. Entry filter: Mark Minervini-style pocket pivot breakout indicator (third-party TradingView script); green marker = condition true; any trade taken when his rule condition is not true is flagged as a rule violation.
16. Cumulative risk curve: total loss if every stop is hit (worst case), tracked daily and pre-market; check whether risk falls as profits rise; leverage for short-term trades increases it. Example: Rs 1 lakh per stock, 5% risk each, "max loss Rs 50,000" (only consistent with ~10 positions; transcript may be wrong).
17. Equity curve: draw a trend line on the equity curve (taught by Ashwin sir); if it breaks, reduce positions.
18. Weekly review (swing): 5-day period, compare each holding's return vs Nifty 500; classify alpha / in line / lagging; find capital tied up without returns; rotate (example: take half the capital out of two stocks to build a new position).
19. Liquidity: his analysis of trades in stocks with less than Rs 10 crore daily volume (value) showed losses; host notes Ashwin uses a minimum average daily volume of about Rs 50 crore, maybe Rs 100 crore.
20. AI findings on his real data (numbers as heard): 66 positions after merging partial entries, loss of Rs 48,000 after 32 trades; position size jumping without reason; repeatedly returning to stocks that already caused losses; overtrading in bad market phases; untagged trades.
21. Example question: stop hit at 5% but stayed in for another 2% to 3%; count such cases over 6 months.
22. MFE/MAE monthly: e.g. a strategy books only 15% profit on average while stocks moved further; in the current market stocks are not moving more than 10%, in strong markets at least 25%; adapt trailing rules to the market regime.
23. Simulation: (a) cap every loss at 5% and recompute P&L (result not given); (b) holding winning trades 2 more days would raise profit from Rs 4.82 lakh to Rs 6.1 lakh.
24. Routine: after close, tag every trade with its strategy, note what went wrong in biggest losses and right in winners; at night review next-day actions; pre-market review total risk and recent repeated mistakes; weekly capital-tie-up review; monthly audit (MAE, MFE, simulation).
25. Process notes: stay isolated from news during market hours to avoid bias; keep a trading buddy with a similar style.
26. Tool setup (not a trading rule): Claude desktop project + memory + broker API (Dhan, token valid 24 hours), FIFO trade matching, Order ID vs Trade ID vs position levels, multi-broker consolidation, TradingView chart library, historical data subscription Rs 500 per month.

**B. Rules**
1. **R9.1** Rule: Swing trailing stop: initial stop 5% below entry; when profit reaches +5% (1R) move stop to breakeven; at +10% (2R) trail further; consider booking/trimming when profit is up 5% to 7%.
   - Type: swing
   - Market: Indian cash stocks
   - Timeframe: daily (end-of-day checks)
   - Entry: any swing entry (rule is an exit module)
   - Stop: 5% initial; breakeven after 1R
   - Exit/Target: trail at 2R (trail level not given); partial booking alert at +5% to +7%
   - Conditions/filters: none
   - Data needed to test: daily OHLC
   - Testable on history: yes
   - Speaker's claim: none (personal rulebook)
   - Clarity: high
2. **R9.2** Rule: Use one of three swing stops checked end of day: strict stop at 5% to 7% ("57" in transcript), a break of the low of the 5-day moving average, or a time-based stop.
   - Type: swing
   - Market: Indian cash stocks
   - Timeframe: daily
   - Entry: n/a
   - Stop: 5% to 7% (transcript may be wrong); 5-day MA low break (definition unclear); time stop (duration not given)
   - Exit/Target: exit when any stop condition is true at end of day
   - Conditions/filters: none given
   - Data needed to test: daily OHLC
   - Testable on history: yes (for the % and 5-day MA versions)
   - Speaker's claim: none
   - Clarity: medium
3. **R9.3** Rule: Time stop: normal swing hold is at most 7 to 8 days; if a position has not moved (stop not hit, no progress), trim it (example HDFC Bank after 41 days).
   - Type: swing
   - Market: Indian cash stocks
   - Timeframe: daily
   - Entry: n/a
   - Stop: time-based, about 7 to 8 days
   - Exit/Target: trim non-moving positions (trim size not given)
   - Conditions/filters: "not moving" threshold not given
   - Data needed to test: daily OHLC
   - Testable on history: yes
   - Speaker's claim: none
   - Clarity: medium
4. **R9.4** Rule: In the cash market, take no new strategy entries before 9:30 (Nikhil) or before 10:00 (host).
   - Type: intraday / swing entry timing
   - Market: Indian cash stocks
   - Timeframe: 5-min / 15-min, time of day
   - Entry: only after 9:30 (or 10:00)
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: applies to new entries, not to exits
   - Data needed to test: 5-min OHLC
   - Testable on history: yes (compare breakout entries before vs after 9:30/10:00)
   - Speaker's claim: over 70% of Nikhil's pre-9:30 trades failed to make a new high and move further; most of host's pre-10:00 trades lost money
   - Clarity: high
5. **R9.5** Rule: Book profits on existing longs by selling into strength between 9:15 and 9:30.
   - Type: intraday (exit timing for swing positions)
   - Market: Indian cash stocks
   - Timeframe: 5-min, time of day
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: sell into strength in the 9:15 to 9:30 window
   - Conditions/filters: position in profit; "strength" not defined
   - Data needed to test: 5-min OHLC
   - Testable on history: yes (compare exit price in 9:15 to 9:30 vs later exits)
   - Speaker's claim: host gets "very good results" between 9:15 and 9:30; his profit-booking ratio is highest in cash market
   - Clarity: medium
6. **R9.6** Rule: Trade only stocks with average daily traded value of at least Rs 50 crore (stricter: Rs 100 crore); avoid stocks below Rs 10 crore.
   - Type: swing / intraday filter
   - Market: Indian cash stocks
   - Timeframe: daily
   - Entry: filter before any entry
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: ADV lookback not given
   - Data needed to test: daily OHLC + volume (traded value)
   - Testable on history: yes
   - Speaker's claim: Nikhil's P&L in stocks under Rs 10 crore daily volume was negative
   - Clarity: high
7. **R9.7** Rule: Every week, compare each holding's 5-day return with Nifty 500; classify as alpha / in line / lagging; move capital out of laggards (example half the capital from two laggards) into new positions.
   - Type: swing
   - Market: Indian cash stocks
   - Timeframe: weekly (5-day window)
   - Entry: new positions funded by rotation
   - Stop: n/a
   - Exit/Target: cut/trim laggards vs Nifty 500 (lag threshold not given)
   - Conditions/filters: benchmark Nifty 500
   - Data needed to test: daily OHLC of stocks and Nifty 500
   - Testable on history: yes
   - Speaker's claim: helps find capital tied up without returns
   - Clarity: medium
8. **R9.8** Rule: Draw a trend line on your equity curve; when it breaks, reduce positions.
   - Type: other (portfolio risk)
   - Market: any strategy equity curve
   - Timeframe: daily
   - Entry: n/a
   - Stop: equity-curve trend-line break
   - Exit/Target: reduce exposure (amount not given)
   - Conditions/filters: trend-line construction not given
   - Data needed to test: strategy daily equity curve
   - Testable on history: partly (trend line must be defined, e.g. regression or MA proxy)
   - Speaker's claim: taught by Ashwin sir
   - Clarity: medium
9. **R9.9** Rule: Allocate between strategies by trailing 3-month results: if momentum has not worked for 3 months while pullback has, cut momentum exposure and favour pullback (after validation).
   - Type: swing / positional (strategy rotation)
   - Market: Indian cash stocks
   - Timeframe: monthly review, 3-month lookback
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: reduce exposure to the failing strategy (amount not given)
   - Conditions/filters: momentum and pullback strategy definitions not given
   - Data needed to test: daily OHLC, strategy trade logs
   - Testable on history: yes
   - Speaker's claim: some strategies go through periods when they don't make money
   - Clarity: medium
10. **R9.10** Rule: Position sizing: max 5% of portfolio per position, every position must have a stop (default 5% to 7% if none set), and track cumulative portfolio risk (loss if all stops hit) daily before the open.
    - Type: swing (risk)
    - Market: Indian cash stocks
    - Timeframe: daily
    - Entry: size at most 5% of capital
    - Stop: per position; default 5% to 7%
    - Exit/Target: n/a
    - Conditions/filters: cumulative risk should fall as profits rise; leverage raises it (no cap number given)
    - Data needed to test: daily OHLC, position log
    - Testable on history: yes (as sizing overlay)
    - Speaker's claim: example Rs 1 lakh per stock, 5% risk, max loss Rs 50,000 (inconsistent, transcript may be wrong)
    - Clarity: medium
11. **R9.11** Rule: Only take trades when a pocket pivot breakout condition (Minervini-style TradingView indicator) is true; trades without it are rule violations.
    - Type: swing
    - Market: Indian cash stocks
    - Timeframe: daily
    - Entry: pocket pivot breakout signal true (definition not given in video)
    - Stop: not given
    - Exit/Target: not given
    - Conditions/filters: third-party indicator parameters not given
    - Data needed to test: daily OHLC + volume
    - Testable on history: partly (needs a standard pocket pivot definition)
    - Speaker's claim: none
    - Clarity: low
12. **R9.12** Rule: When choosing a trade in a sector, pick the stock with the best relative strength among its sector peers.
    - Type: swing
    - Market: Indian cash stocks
    - Timeframe: daily
    - Entry: strongest RS stock in sector (RS method and lookback not given)
    - Stop: not given
    - Exit/Target: not given
    - Conditions/filters: sector classification needed
    - Data needed to test: daily OHLC, sector mapping
    - Testable on history: partly (RS definition must be assumed)
    - Speaker's claim: a better option was often available in the same sector
    - Clarity: low
13. **R9.13** Rule: Delay exits on winning trades by 2 more trading days (simulation rule).
    - Type: swing
    - Market: Indian cash stocks
    - Timeframe: daily
    - Entry: n/a (applies to existing strategy)
    - Stop: unchanged
    - Exit/Target: original exit date + 2 trading days for winners
    - Conditions/filters: only trades that were in profit at planned exit
    - Data needed to test: daily OHLC, trade log
    - Testable on history: yes
    - Speaker's claim: on his data profit would rise from Rs 4.82 lakh to Rs 6.1 lakh (about +27%, derived)
    - Clarity: medium
14. **R9.14** Rule: Review MFE/MAE monthly and adapt trailing/targets to the market regime: in weak markets stocks rarely move more than 10%, in strong markets at least 25%; if a strategy captures only ~15% while moves are bigger, widen the trail.
    - Type: swing
    - Market: Indian cash stocks
    - Timeframe: monthly review
    - Entry: n/a
    - Stop: n/a
    - Exit/Target: trailing width tuned to regime (exact mapping not given)
    - Conditions/filters: regime definition not given
    - Data needed to test: daily OHLC, trade log
    - Testable on history: yes
    - Speaker's claim: current market moves not more than 10%, strong markets at least 25%
    - Clarity: low

**C. Forecasts / claims to track** (video date not given)
- No market forecasts. Claims to test: pre-9:30 entries fail >70% of the time; pre-10:00 cash entries mostly lose; selling into strength works best 9:15 to 9:30; stocks under Rs 10 crore daily value lose money; holding winners 2 more days adds ~27% to profit.

**D. Comment**
The journaling tool itself is not testable, but the opening-time claim (R9.4) and liquidity filter (R9.6) come from the speakers' own trade data and are cheap to verify on 5-min and daily data. The 5% / breakeven-at-1R / trail-at-2R ladder and the weekly 5-day RS rotation are clean modules to bolt onto other entries. Weakness: most numbers come from one trader's sample, with some garbled audio ("57", "5:15", Rs 50,000 example).

---

## Top 10 most promising rules (all videos)

1. **R7.2** Breakout to fresh high after tight consolidation above a rising 20-day EMA, RSI ~70, 7 to 10 day hold: fully specified (entry, stop, target, hold) and testable on daily data alone.
2. **R9.4** No new cash-market entries before 9:30 / 10:00: comes with a hard claim from real journals (>70% failure) and works as a filter for every intraday system.
3. **R5.1** Midday index option selling when 15-min ADX is falling and below 20: unusual, codeable theta filter; can be proxied with index range before using option data.
4. **R8.1** 15-min 9/21 EMA crossover with the "EMA gap must widen" filter: simple to code, and the gap filter is a quantifiable anti-chop rule.
5. **R9.1** 5% initial stop, breakeven at +1R, trail at +2R: a ready exit module to combine with R7.x swing entries.
6. **R9.6** Liquidity floor of Rs 50 to 100 crore daily value: cheap filter with a stated loss pattern below Rs 10 crore.
7. **R1.1** GARP screen (growth >15%, PEG <1.2, FII and DII both buying, mcap >= Rs 10,000 cr): fully numeric investing screen; needs point-in-time fundamentals.
8. **R9.7** Weekly 5-day relative-performance rotation vs Nifty 500: simple systematic capital rotation, easy to backtest.
9. **R1.3** Expiry closing-auction last-minute spike and reversion to 30-min VWAP from 7 Dec 2026: a clean natural experiment on market structure.
10. **R9.13** Hold winners 2 extra days: one-line tweak with a large claimed gain (+27%) that can be tested on any of the swing strategies above.

---

## CSV (all rules)

```csv
video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
"uli9Dh5sM0Q","(title not in file) Groww stock analysis with six GARP filters","GARP screen: sales growth >15%, profit growth >15%, PEG <1.2, FII holding up >=1% QoQ, DII holding up >=1% QoQ, market cap >= Rs 10,000 cr","investing","Indian listed stocks","Quarterly","Buy/watchlist stocks passing all six filters","not given","not given","Growth period not given; PEG ideal <=1, 1.1-1.2 borderline accepted; 1% may be points or relative (not given)","fundamentals; quarterly shareholding pattern; market cap; daily OHLC","partly","Only 8 of hundreds of stocks passed; only 1 large cap (Groww)","high"
"uli9Dh5sM0Q","(title not in file) Groww stock analysis with six GARP filters","Prefer companies whose growth comes with rising YoY market share in core segments (add-on to GARP screen)","investing","Indian listed stocks (example broker Groww)","Yearly / quarterly","Number not given (qualitative add-on)","not given","not given","Groww example: equity derivatives share 8.6% to 11%, stocks 12.9% to 15.4%, MTF 1.6% to 2.7%, MF 13.1% to 14.8%","fundamentals; industry market-share data","partly","Rising market share is an encouraging sign","medium"
"uli9Dh5sM0Q","(title not in file) Groww stock analysis with six GARP filters","During closing-auction (CAS) expiry settlement regime expect a large last-1-minute candle on index expiry days; avoid holding expiring positions into the last minute; normal closes expected after switch back to 30-min VWAP on 7 Dec 2026","options","Index F&O (Nifty/Sensex expiries implied)","1-min, expiry day close","n/a (risk rule)","n/a","Exit expiring positions before final minute (implied)","Only during CAS regime; start date not given; ends 7 Dec 2026 per SEBI circular of 15 Oct","1-min index/futures data on expiry days; CAS start date","yes","Last 1-min expiry candle was big green or red under CAS; Groww F&O revenue share fell 51.9% to 44.8% QoQ","medium"
"w7ZkMNfK1FQ","GTA 6 Launch: Which Stocks Could Benefit?","Around GTA 6 launch watch Take-Two (US), Nazara Technologies, Creative Newtech, Rashi Peripherals as potential beneficiaries","swing","Take-Two Interactive (US); Nazara, Creative Newtech, Rashi Peripherals (India)","Days to months around launch (not given)","not given","not given","not given","GTA 6 launch date not given","daily OHLC; news (event date)","partly","These stocks could benefit; Take-Two guides FY27 net bookings USD 8-8.2 bn (+19% to 22%)","low"
"w7ZkMNfK1FQ","GTA 6 Launch: Which Stocks Could Benefit?","When a PC version of GTA 6 is announced/released expect higher gaming hardware demand, positive for Rashi Peripherals and Creative Newtech","swing","Rashi Peripherals, Creative Newtech (India)","not given","On PC-version announcement/release (date not given)","not given","not given","none given","daily OHLC; news; company revenue","partly","PC version could raise gaming hardware demand","low"
"0H8wezRPA3c","This Sector is a MultiBagger in India !!!! #Face2Face with Mr. Priyam Shah.","Hold a basket of Indian civil-aerospace supply-chain stocks (Azad Engineering, PTC Industries, Dynamatic Technologies, auto-component makers entering aerospace) as a multi-year structural theme","investing","Indian aerospace/defence component stocks","Multi-year (1 to 2 decades)","not given","not given","not given","5-year growth visibility, capacity expansion, new product entry, growing order book; check how much growth is priced in (no valuation number)","daily OHLC; fundamentals","partly","Profit pool could grow 10x-20x in 1-2 decades; Boeing/Airbus to at least double India sourcing by 2030","medium"
"0H8wezRPA3c","This Sector is a MultiBagger in India !!!! #Face2Face with Mr. Priyam Shah.","Rank aerospace suppliers on wallet share and its expected rise (Azad ~1% to 2-5% in 4-5 yrs), qualified components (~1,400; 36-48 months each), beating own growth guidance (25-30%), plant near full capacity with new capacity coming, move to hot-section products","investing","Indian aerospace component stocks","Yearly review","Number not given (ranking checklist)","not given","not given","Valuation cut-off not given","fundamentals; guidance history (news); capacity data","partly","Azad has beaten its 25-30% guidance several times","medium"
"0H8wezRPA3c","This Sector is a MultiBagger in India !!!! #Face2Face with Mr. Priyam Shah.","When global airline capacity utilization (load factor) is about 85% or higher, aircraft production must rise: bullish for aerospace supply chain","macro","Aerospace supplier stocks (India and global)","Monthly","Load factor crosses ~85% (exact measure not given)","not given","not given","2025 passengers and utilization above 2019 levels","monthly IATA load factor; monthly prices of aerospace supplier stocks","partly","At ~85%+ utilization the industry has to raise production","medium"
"0H8wezRPA3c","This Sector is a MultiBagger in India !!!! #Face2Face with Mr. Priyam Shah.","Large Indian foreign defence purchases (Rafale, C-130J, Apache type) carry 25-35% offset obligations; Indian precision manufacturers benefit after such deals","macro","Indian defence/aerospace precision manufacturers (listed names not specified)","Months to years after deal","On deal signing/announcement (dates not given)","not given","not given","Offset clause present","daily OHLC; news (deal dates)","partly","Offset about 25-35% of contract value; C-130 line with Tata and ~500 Indian suppliers","medium"
"1VC4j2aYINQ","(title not in file) Intraday index option selling with ADX","Sell index options when 10/15-min ADX is falling (preferably below 20) from about 10:30-11:00 onward; hold while index stays rangebound (example to end of day)","options","Nifty, BankNifty, Sensex, Midcap Nifty, FinNifty","10-min or 15-min","ADX turning down and ideally <20 from 10:30-11:00 onward","not given (transcript cut off)","not given; example implies end of day","Any day incl. expiry; strike/structure not given; ADX period not given","15-min index OHLC; options chain / option prices","partly","Example day: ADX started falling at 11:15 candle and index did not move till close","medium"
"1VC4j2aYINQ","(title not in file) Intraday index option selling with ADX","Volatility highest 9:15 to 9:45/10:00 and lowest 10:30/11:00 to 1:00/1:30 pm (until Europe opens); enter in first window only with high risk appetite","intraday","Indian indices","5-min / 15-min time of day","n/a (timing filter)","n/a","n/a","Expiry day timings shift (amount not given)","5-min index OHLC","yes","Market dances and spikes early, stays calm midday","medium"
"37QfSHokop4","Confusing Mutual Fund Schemes explained | Finology Academy of Mutual Funds Ep 3","Choose direct plan over regular plan of the same scheme; gain about 1% per year","investing","Indian mutual funds","Long term","Same scheme, direct plan","n/a","n/a","For investors who manage own fund choice and emotions; commission ~0.7-1% (transcript 7.8 may be wrong)","daily NAV of direct and regular plans","yes","Rs 99 vs Rs 98 of every Rs 100 invested; commission mostly under 1%","high"
"37QfSHokop4","Confusing Mutual Fund Schemes explained | Finology Academy of Mutual Funds Ep 3","Between two very similar funds prefer the one with lower TER","investing","Indian mutual funds","Long term","At fund selection","n/a","n/a","Funds must be very similar; TER cap stated as 2.1%","NAV history; TER history","yes","Lower TER is a valid tie-breaker","medium"
"37QfSHokop4","Confusing Mutual Fund Schemes explained | Finology Academy of Mutual Funds Ep 3","Hold equity funds past exit-load window: most charge 1% within 1 year (PPFAS Flexi Cap example 2% within 1 yr, 1% within 2 yrs); liquid funds about 1 week or none","investing","Indian mutual funds","1-2 years minimum for equity","n/a","n/a","Redeem after exit-load period","Check each scheme's exit-load schedule","fund exit-load schedules; NAV","yes","No equity fund seen with exit load beyond 2 years","high"
"37QfSHokop4","Confusing Mutual Fund Schemes explained | Finology Academy of Mutual Funds Ep 3","Fixed-fee advisor (example Rs 25,000) vs distributor ~1% of corpus: at Rs 5 lakh corpus fixed fee = 5% (not viable); cheaper for large corpus; 1% AUA advisors cost same as distributor","other","Indian mutual fund investors","Yearly cost","n/a","n/a","n/a","Break-even about Rs 25 lakh corpus (derived by analyst, not stated)","none (arithmetic only)","no","Rs 25,000 on Rs 5 lakh = 5%, cannot be justified","medium"
"48CUlVx0Z5U","5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa","Buy strong rebound from EMA cluster on above-average volume with RSI >60 and RS turning up; hold 7-10 days (Cipla template)","swing","Indian large caps (example Cipla)","Daily","Rebound bar from EMA cluster (example buy near 1417)","Below EMA cluster (example 1375, ~2.96% below, derived)","Example 1525 (~+7.62%, derived) or time exit at 7-10 days","Volume above average (lookback not given); RSI >60 (period not given); RS vs benchmark turning higher; EMA lengths not given","daily OHLC + volume; benchmark index","yes","Short-term momentum trade for 7-10 days","medium"
"48CUlVx0Z5U","5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa","Buy breakout to fresh high after tight consolidation above rising 20-day EMA with RSI near 70 and positive RS; hold 7-10 days (GAIL template)","swing","Indian stocks (example GAIL India)","Daily","Fresh high above consolidation (example near 190)","Example 180 (~5.26% below, derived)","Example 205 (~+7.89%, derived) or time exit at 7-10 days","20-day EMA rising; price held above it during consolidation; RSI ~70; RS positive; tightness not quantified","daily OHLC + volume; benchmark index","yes","none beyond the call","high"
"48CUlVx0Z5U","5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa","After sharp reversal up from 200-day EMA, buy consolidation near recent highs above a round-number zone with RSI near 70 and positive RS; hold 7-10 days (HDFC Bank template)","swing","Indian large caps (example HDFC Bank)","Daily","Example 808.15 while holding above Rs 800 zone","Example 755 (~6.58% below, derived)","Example 875 (~+8.27%, derived) or time exit at 7-10 days","Prior reversal from 200-day EMA; consolidation near recent highs; RSI ~70; RS positive","daily OHLC; benchmark index","yes","none beyond the call","medium"
"48CUlVx0Z5U","5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa","Buy consolidation just above a recent breakout zone after reclaiming all key EMAs with RSI ~61 and improving momentum; stop at breakout level; hold 7-10 days (Sun Pharma template)","swing","Indian stocks (example Sun Pharma)","Daily","Example 1871.5","Breakout zone (example 1790, ~4.35% below, derived)","Example 2025 (~+8.20%, derived) or time exit at 7-10 days","Price above all key EMAs (lengths not given); RSI ~61","daily OHLC","yes","Bullish structure maintained","medium"
"48CUlVx0Z5U","5 Stocks To Buy or Sell Today | 19 November 2026 | Share Market Today | 5paisa","Buy extension to fresh multi-month highs on heavy volume with steeply rising EMAs, RSI near 79 and RS at new highs (no overbought filter); hold 7-10 days (SBI template)","swing","Indian large caps (example SBI)","Daily","Example 1135 above Rs 1130 multi-month high","Example 1070 (~5.73% below, derived)","Example 1200 (~+5.73%, derived) or time exit at 7-10 days","Heavy volume (multiple not given); EMAs rising steeply; RSI ~79; RS line at new highs; lookback not given","daily OHLC + volume; benchmark index","yes","none beyond the call","medium"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","15-min: long when 9 EMA crosses above 21 EMA, short when it crosses below; hold while crossover lasts; skip when price is sideways or EMA gap stays small and does not widen","intraday","Nifty 50 and stocks","15-min","On crossover candle close","not given","Opposite crossover (implied); can carry as BTST","Trending structure (HH-HL / LH-LL); EMA gap must widen after cross (threshold not given)","15-min OHLC","yes","Captures big trends (Nifty 22,350 to 22,700 example); bad signals in sideways markets","high"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","In a 15-min uptrend (HH-HL, price above 9 and 21 EMA) buy pullbacks consolidating near the EMAs; in downtrend short pullbacks into EMAs","intraday","Nifty 50 and stocks","15-min","Pullback/consolidation at 9 or 21 EMA in trend direction (trigger not given)","not given","not given (until trend changes, implied)","Trend must be intact","15-min OHLC","yes","EMAs act as support in uptrend and resistance in downtrend","medium"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","Trade in direction of 15-min Supertrend colour (green long, red short) only when the Supertrend line is sloping; ignore while flat","intraday","Nifty 50 and stocks","15-min","Supertrend colour with sloping line (settings not given)","not given","not given (opposite colour implied)","Flat line = sideways = no trade (flatness threshold not given)","15-min OHLC","yes","Flat Supertrend periods match sideways action where intraday traders cannot profit","medium"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","In sideways market buy when 15-min RSI spends time below 30 then crosses back above 30 (or 40)","intraday","Nifty 50 and stocks","15-min","RSI cross back above 30 (alt 40) after time below 30","not given","not given (RSI near 70 turning down = booking cue)","Sideways market only; RSI period and minimum time below 30 not given","15-min OHLC","yes","Example: bounces after both RSI crosses above 30","medium"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","In sideways market sell/short or book profit when 15-min RSI turns down after staying above 70 for a while; never sell just because RSI is 70/80/90","intraday","Nifty 50 and stocks","15-min","RSI comes down from above 70 (exact trigger level not given)","not given","not given","Sideways market only; time in overbought not given","15-min OHLC","yes","RSI near 70 then turning down gives profit-booking opportunity","medium"
"4UJ0GktXJjU","(title not in file) Three intraday indicators: 9/21 EMA crossover, Supertrend, RSI","Regime switch: trending (HH-HL/LH-LL, crossover present) use EMA crossover and Supertrend, ignore RSI; sideways use RSI, ignore crossover/Supertrend","intraday","Nifty 50 and stocks","15-min","Per crossover/Supertrend rules in trends, RSI rules in ranges","not given","not given","Trend defined by swing structure (swing length not given)","15-min OHLC","yes","Combining leading and lagging indicators by regime avoids false signals","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Swing trailing stop: initial stop 5%; at +5% (1R) move to breakeven; at +10% (2R) trail further; consider booking/trimming at +5% to +7%","swing","Indian cash stocks","Daily (end-of-day checks)","Any swing entry (exit module)","5% initial; breakeven after 1R","Trail at 2R (level not given); partial booking alert at +5-7%","none","daily OHLC","yes","none (personal rulebook)","high"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Use one of three end-of-day swing stops: strict 5-7% stop (heard as 57), break of the low of the 5-day moving average, or a time-based stop","swing","Indian cash stocks","Daily","n/a","5-7% (transcript may be wrong); 5-day MA low break (definition unclear); time stop (duration not given)","Exit when any stop condition is true at close","none given","daily OHLC","yes","none","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Time stop: normal swing hold at most 7-8 days; trim positions that have not moved (example HDFC Bank after 41 days)","swing","Indian cash stocks","Daily","n/a","Time-based ~7-8 days","Trim non-moving positions (size not given)","No-progress threshold not given","daily OHLC","yes","none","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","No new cash-market strategy entries before 9:30 (Nikhil) or before 10:00 (host)","intraday","Indian cash stocks","5-min / 15-min time of day","Only after 9:30 (or 10:00)","n/a","n/a","Applies to new entries, not exits","5-min OHLC","yes","Over 70% of Nikhil's pre-9:30 trades failed to make a new high and move further; most of host's pre-10:00 trades lost","high"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Book profits on existing longs by selling into strength between 9:15 and 9:30","intraday","Indian cash stocks","5-min time of day","n/a","n/a","Sell into strength 9:15-9:30","Position in profit; strength not defined","5-min OHLC","yes","Host gets very good results selling 9:15-9:30","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Trade only stocks with average daily traded value >= Rs 50 crore (stricter Rs 100 crore); avoid stocks below Rs 10 crore","swing","Indian cash stocks","Daily","Filter before entry","n/a","n/a","ADV lookback not given","daily OHLC + volume (traded value)","yes","Nikhil's P&L in stocks under Rs 10 crore daily volume was negative","high"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Weekly: compare each holding's 5-day return vs Nifty 500; classify alpha/in line/lagging; move capital out of laggards (e.g. half from two laggards) into new positions","swing","Indian cash stocks","Weekly (5-day window)","New positions funded by rotation","n/a","Trim/cut laggards vs Nifty 500 (threshold not given)","Benchmark Nifty 500","daily OHLC of stocks and Nifty 500","yes","Finds capital tied up without returns","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Draw a trend line on the equity curve; when it breaks, reduce positions","other","Any strategy equity curve","Daily","n/a","Equity-curve trend-line break","Reduce exposure (amount not given)","Trend-line construction not given","strategy daily equity curve","partly","Taught by Ashwin sir","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Strategy rotation: if momentum has not worked for 3 months while pullback has, cut momentum exposure and favour pullback (after validation)","swing","Indian cash stocks","Monthly review, 3-month lookback","n/a","n/a","Reduce exposure to failing strategy (amount not given)","Strategy definitions not given","daily OHLC; strategy trade logs","yes","Strategies go through periods when they don't make money","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Max 5% of portfolio per position; every position has a stop (default 5-7% if none set); track cumulative risk (loss if all stops hit) daily pre-market","swing","Indian cash stocks","Daily","Size at most 5% of capital","Per position; default 5-7%","n/a","Cumulative risk should fall as profits rise; no cap number given","daily OHLC; position log","yes","Example Rs 1 lakh per stock, 5% risk, max loss Rs 50,000 (inconsistent, transcript may be wrong)","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Only take trades when a pocket pivot breakout condition (Minervini-style TradingView indicator) is true; others are rule violations","swing","Indian cash stocks","Daily","Pocket pivot breakout signal true (definition not given)","not given","not given","Third-party indicator parameters not given","daily OHLC + volume","partly","none","low"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Within a sector, pick the stock with the best relative strength among peers","swing","Indian cash stocks","Daily","Strongest RS stock in sector (method and lookback not given)","not given","not given","Sector mapping needed","daily OHLC; sector classification","partly","A better option was often available in the same sector","low"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Delay exits on winning trades by 2 more trading days","swing","Indian cash stocks","Daily","n/a (applies to existing strategy)","Unchanged","Planned exit + 2 trading days for winners","Only trades in profit at planned exit","daily OHLC; trade log","yes","On his data profit rises from Rs 4.82 lakh to Rs 6.1 lakh (~+27%, derived)","medium"
"9DRRaq00dfU","Make your Trading Report Card using AI !! #Face2Face with Mr.Nikhil Zelawat.","Review MFE/MAE monthly and tune trailing to regime: weak markets moves rarely >10%, strong markets >=25%; if strategy captures only ~15% while moves are bigger, widen trail","swing","Indian cash stocks","Monthly review","n/a","n/a","Trailing width tuned to regime (mapping not given)","Regime definition not given","daily OHLC; trade log","yes","Current market moves not more than 10%, strong markets at least 25%","low"
```

Self-check: all 9 transcripts read to their last line (Video 5 transcript itself ends at 2:14; Video 2 has no rules). Rules per video: V1 3, V2 0, V3 2, V4 4, V5 2, V6 4, V7 5, V8 6, V9 14 = 40 rules, all 40 in the CSV.

ALL FILES DONE: 9
