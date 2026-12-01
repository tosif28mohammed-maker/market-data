# Batch 4 of 9: extraction results

Source file: Batch_04_of_09.txt (6 transcripts). Videos are in the order they appear in the file.

Note: Video 1 (UAZ8pZhCntU) had no link, title or channel lines in the file; the link was built from the file ID and the title/channel are marked as not given.


---

### Video 1: Title not given in file (topic: types of equity mutual funds explained) | Channel not given in file (speaker promotes 'Finology 30' and refers to the same mutual fund series as Video 6, so most likely Pranjal Kamra / Finology) | https://www.youtube.com/watch?v=UAZ8pZhCntU (built from the file ID; the file had no link line)

Date of video: Not given. Mentions a February 2026 SEBI change, so published 2026 or later.

**Useful: PARTLY - mostly category education. Useful parts: exact SEBI allocation floors (lets us build rules-based category proxy portfolios) and three testable claims (25-30 stock diversification limit, broad mandates beat narrow ones, sector/thematic funds crash harder).**


**A. Detailed notes**

1. SEBI reclassified mutual funds in 2017. Before that one AMC could run 2-3 large-cap-type funds under different names (examples given: 'Prime Companies Fund', 'Blue Chip Fund') and the sales team pushed whichever one was doing well at the time. After 2017: only ONE fund per category per AMC.
2. Before 2017 some funds labelled large cap took extra mid/small cap risk to show higher returns, without telling investors.
3. February 2026 (as heard): SEBI simplified funds further into 5 buckets: Equity, Debt, Hybrid, Life-cycle funds, Others. 'Others' = Index funds, ETFs, Funds of Funds.
4. Market cap = total number of shares x price of one share. Example: price ₹200 x 10 shares = ₹2,000.
5. Cap ranking by market cap: rank 1-100 = large cap; rank 101-250 = mid cap; everything after rank 250 (about 4,500-5,000 companies) = small cap. Micro cap / nano cap is NOT a separate category for mutual fund regulation.
6. Large cap fund: at least 80% of AUM in the top 100 companies. Remaining 20% can be cash, liquidity, or mid/small caps.
7. Mid cap fund: at least 65% of AUM in companies ranked 101-250. Rest can go anywhere.
8. Small cap fund: at least 65% of AUM in small caps. Rest can go anywhere.
9. Multi cap fund: at least 25% in large cap + at least 25% in mid cap + at least 25% in small cap = 75% fixed. Remaining 25% is flexible (more of any cap, or cash).
10. Flexi cap fund: manager can put everything in any one cap. Only condition: at least 65% must be in equity shares; up to 35% can be in cash or debt and it still counts as an equity fund.
11. Focused fund: hard limit of maximum 30 stocks. Speaker: normal funds hold 70, 80, 100, 120 stocks, so one stock moving makes no difference.
12. CLAIM: 'multiple scientific reports' say that after 25-30 stocks from different sectors (well diversified), adding more stocks does not add diversification benefit. With 30 stocks, if 1-2 stocks do well the portfolio moves meaningfully.
13. Value funds: SEBI gives no hard definition of 'value', so it depends on the fund manager. Speaker has seen value funds holding expensive growth stocks. He calls value/contrarian strategy categories an excuse for AMCs to launch another disguised flexi cap fund. 'Growth' is not allowed as its own strategy category.
14. Mutual fund options: growth option (dividend reinvested) vs dividend option (dividend paid out).
15. ELSS / tax saver: 3-year lock-in. ₹1.5 lakh deduction under 80C only in the old tax regime; no deduction in the new regime, so the category is becoming less relevant. Speaker likes it because the lock-in forces 3 years of discipline. Other funds can be exited any day, paying only about 1% exit load. Don't put money you may need into ELSS.
16. Thematic funds (AI, solar, EV) and sector funds (pharma, IT, FMCG): speaker dislikes them. Logic: you pay a fund manager (~1.5% fee, as heard) for his stock-picking skill, then restrict him to one sector. If you are confident a sector will do well for the next 5 years, you can pick 4-5 good stocks yourself.
17. CLAIM: the broader the mandate, the easier it is for the fund manager to outperform. Speaker prefers flexi cap and focused categories.
18. CLAIM: sector/thematic funds rise a lot in good times and get hit very hard in falls. If the sector stays down for 2-5 years, investors are badly disappointed and start saying mutual funds are a scam.

**B. Rules**

1. **Rule:** Classify Indian stocks by full market-cap rank: rank 1-100 = large cap, 101-250 = mid cap, 251 onward = small cap; use these buckets to build category proxy portfolios and benchmarks
   - Type: investing (data definition)
   - Market: Indian listed equities
   - Timeframe: Re-ranking frequency number not given
   - Entry: n/a (classification rule)
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Market cap = total shares x price; no micro/nano-cap bucket for MF purposes
   - Data needed to test: daily OHLC; other: shares outstanding history
   - Testable on history: yes
   - Speaker's claim (if any): none
   - Clarity: high
2. **Rule:** Replicate SEBI category mandates: large cap fund >=80% of AUM in top 100; mid cap >=65% in rank 101-250; small cap >=65% in rank 251+; multi cap >=25% each in large, mid and small (75% fixed, 25% flexible); flexi cap >=65% in equity of any cap (up to 35% cash/debt); focused fund max 30 stocks
   - Type: investing
   - Market: Indian equity mutual funds
   - Timeframe: Ongoing (rebalance frequency number not given)
   - Entry: Build a synthetic portfolio that meets the category floor percentages
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Cap buckets as defined in rule 1
   - Data needed to test: daily OHLC; other: shares outstanding, MF NAV history, fund portfolio disclosures
   - Testable on history: yes
   - Speaker's claim (if any): none (regulatory definitions)
   - Clarity: high
3. **Rule:** Hold about 25-30 stocks spread across different sectors; beyond 25-30 well-diversified stocks, extra stocks add no meaningful diversification benefit
   - Type: investing
   - Market: Indian equities (NSE)
   - Timeframe: Long term (holding period number not given)
   - Entry: Buy 25-30 stocks from different sectors (stock selection method not given)
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: Stocks must come from different sectors; with 30 stocks, 1-2 winners should still move the portfolio meaningfully
   - Data needed to test: daily OHLC (broad stock universe); other: sector classification
   - Testable on history: yes
   - Speaker's claim (if any): 'Multiple scientific reports' show diversification benefit stops increasing after 25-30 stocks
   - Clarity: medium
4. **Rule:** Prefer broad-mandate funds (flexi cap, focused) over narrow-mandate funds (sector, thematic, value); the broader the mandate, the easier it is for the manager to outperform
   - Type: investing
   - Market: Indian equity mutual funds
   - Timeframe: Long term (number not given)
   - Entry: Invest in flexi cap / focused category funds
   - Stop: n/a
   - Exit/Target: number not given
   - Conditions/filters: No numeric filter given
   - Data needed to test: other: MF NAV history by category, benchmark TRI
   - Testable on history: yes
   - Speaker's claim (if any): Broader mandate = easier to outperform
   - Clarity: medium
5. **Rule:** Avoid sector/thematic funds: they rise much more in good phases but fall much harder in bad phases, and a sector can stay down for 2-5 years
   - Type: investing
   - Market: Indian sector/thematic MFs and sector indices (pharma, IT, FMCG; AI, solar, EV themes)
   - Timeframe: Multi-year (2-5 years mentioned)
   - Entry: n/a (avoidance rule)
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Compare against diversified flexi cap funds / broad index
   - Data needed to test: daily OHLC (sector indices); other: MF NAV history
   - Testable on history: yes
   - Speaker's claim (if any): Sector funds get hit very hard in falls; underperformance can last 2-5 years
   - Clarity: medium
6. **Rule:** Use ELSS (3-year lock-in) as a forced-discipline equity holding; expected returns similar to comparable large / large-mid funds with the same strategy
   - Type: investing
   - Market: Indian ELSS funds
   - Timeframe: Minimum 3 years (lock-in)
   - Entry: Entry timing not given
   - Stop: None possible (money locked for 3 years)
   - Exit/Target: After 3-year lock-in (exit rule beyond that not given)
   - Conditions/filters: Old tax regime: 80C deduction up to ₹1.5 lakh; new regime: no deduction; other funds can be exited anytime with ~1% exit load
   - Data needed to test: other: MF NAV history (rolling 3-year returns)
   - Testable on history: partly
   - Speaker's claim (if any): ELSS performs like similar-strategy funds; category becoming less relevant under the new tax regime
   - Clarity: medium
7. **Rule:** Treat 'value' category funds with caution: SEBI has no hard definition of value and some value funds hold expensive growth stocks; check the actual valuation of holdings
   - Type: investing
   - Market: Indian value / contrarian MFs
   - Timeframe: n/a
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Valuation threshold number not given
   - Data needed to test: fundamentals (P/E, P/B of holdings); other: fund portfolio disclosures, MF NAV
   - Testable on history: partly
   - Speaker's claim (if any): Value category is often a disguised flexi cap
   - Clarity: low

**C. Forecasts / claims to track later**

- No market forecasts or price targets.
- Claim to track: ELSS category becoming progressively irrelevant under the new tax regime (check ELSS share of equity MF AUM and flows over time).
- Claim to test: no diversification gain beyond 25-30 stocks.
- Claim to test: broad-mandate funds outperform narrow-mandate (sector/thematic/value) funds more easily.
- Claim to test: sector/thematic funds have much deeper drawdowns and can lag for 2-5 years.

**D. Own comment**

- Most useful part is the rank thresholds and allocation floors: they let us build rules-based category proxies to benchmark any strategy against.
- The 25-30 stock claim is a classic textbook result and easy to verify on NSE data, but Indian stocks become highly correlated in sell-offs, so the benefit may stop earlier in crashes.
- 'Broad mandate is easier to outperform' is asserted, not shown; category-vs-benchmark data can confirm or reject it.
- No timing, entry or exit rules at all. Note for testing (my own knowledge, not the speaker's): AMFI publishes the official cap-rank list twice a year, so re-rank half-yearly to mimic it.

---

### Video 2: I Ranked 12 Investments in India (Worst to Best) | Asset Yogi | https://www.youtube.com/watch?v=Us_S4nggyro

Date of video: Not given. Refers to a SEBI study of 'August 2026' and NPS rules of December 2025, so late 2026.

**Useful: PARTLY - no trading setups, but many exact numbers (tax rates, holding-period cutoffs, yields, return claims) that are useful inputs and checks for long-term asset allocation research.**


**A. Detailed notes**

1. Framework: investor with a 7-10 year horizon, moderate risk, emergency fund already in place. Five parameters: returns, capital safety, liquidity, simplicity, tax efficiency. Tiers: S = top picks, A = great, B = good, C = limited use, D = high caution.
2. Fixed deposit: DICGC insurance up to ₹5 lakh per depositor per bank (principal + interest). Example: 7% FD in the 30% tax slab = roughly 4.9% after tax including cess; with 5% inflation, purchasing power practically does not grow. Breaking before maturity: lower interest or penalty. Tier B.
3. F&O, crypto, intraday: high short-term profit possible but high volatility and capital-loss risk. CLAIM (SEBI study, 'August 2026' as heard): in FY25-26 about 88% of individual F&O traders had net losses and combined losses were more than ₹91,000 crore (numbers as heard; transcript may be wrong, verify in the SEBI report). Crypto: extremely volatile, unregulated, no investor protection. Tier D.
4. PPF: 7.1% per year currently, compounded yearly, fully tax-free. Old regime 80C deduction, max ₹1.5 lakh per year. 15-year maturity; partial withdrawal allowed from the 7th financial year with restrictions. Compared with a 7% FD that gives ~4.9% post-tax in the 30% slab. Tier A.
5. Gold (physical or ETF): main benefit is diversification; may do comparatively well during economic uncertainty or stock corrections (not guaranteed); no regular income, return depends on price only. CLAIM: from 2012-13 to 2018-19 the average Indian gold price only reached about ₹30,000-31,000 per 10 g, i.e. practically no growth for 6 years; then 2024 and 2025 gave very strong returns. Physical gold: making charges, storage, purity risk. Tax: LTCG 12.5% if held more than 12 months (gold ETF) or more than 24 months (physical gold); surcharge excluded. Tier C.
6. Direct stocks: long-term wealth potential, dividends, good liquidity in active stocks. Risk example: ₹5 lakh in one stock that falls 40% = ₹2 lakh loss. Tax: STCG 20% if sold within 12 months; after 12 months, gains up to ₹1.25 lakh tax-free, above that LTCG 12.5%. Needs research, time and discipline. Tier B.
7. Government securities: central government rupee bonds have sovereign backing, credit risk practically zero. CLAIM: Indian G-sec yields historically gave 6-8% per year (actual yield depends on maturity and prevailing rates). Interest-rate risk example: you hold a 7% coupon bond; similar bonds now yield 8%; your bond's market price falls. Secondary-market buyers not always available. Interest is taxable. Tier B.
8. Real estate: CLAIM rental yield usually only 2-3% per year; residential capital appreciation about 5% on average even in good cities; total about 7-8% per year. Commercial can be better but has vacancy risk. Concentration example: ₹80 lakh in one property and one location. Low liquidity (months to sell), stamp duty, registration, maintenance, tenant-occupation and legal risk. Tax: LTCG 12.5% after 24 months without indexation; property bought before 23 July 2024 can choose 20% with indexation; rent taxed at slab. Tier B (because of self-use).
9. REITs: small-ticket access to commercial property, like a mutual fund for real estate. SEBI requires at least 90% of net distributable cash flow to be distributed. Risks: occupancy falls, market price fluctuates, distribution components taxed differently. Role is supplementary. Tier C.
10. Active equity mutual funds: professional management, diversification. CLAIM: an on-screen table shows that in each category most active funds beat their benchmark over the last 5 years, especially mid cap and small cap (exact numbers not in transcript). Limits: higher expense ratio than index funds; hard to identify consistent outperformers. Tier S.
11. Debt mutual funds: corporate bonds, G-secs and other debt; diversification; liquidity (open-ended, redeem on business days, exit load may apply); tax deferral (growth option taxed only on redemption, unlike FD interest taxed yearly). Specified debt fund units bought after April 2023 are taxed at slab. Risks: interest-rate risk and credit (default) risk. Tier A.
12. NPS: retirement scheme investing in equity, corporate bonds and G-secs. Old regime: extra ₹50,000 deduction under 80CCD(1B) on top of 80C ₹1.5 lakh. Employer contribution deduction also available in the new regime (if employer offers it). December 2025 revised rules (as heard): eligible non-government subscribers at normal exit can take up to 80% lump sum, minimum 20% must buy an annuity; 60% of corpus tax-free, the remaining 20% lump sum taxed at slab; annuity pension taxed at slab; money mostly locked until age 60. Tier C.
13. Index funds and ETFs: replicate an index such as Nifty 50; diversification, low cost, simple; lower expense ratio makes a significant difference to long-term corpus; cannot beat the index. Tier S.
14. Final ranking: S = active equity MFs, index funds/ETFs. A = PPF, debt MFs. B = FD, direct stocks, G-secs, real estate. C = gold, REITs, NPS. D = F&O, crypto, intraday.

**B. Rules**

1. **Rule:** For a 7-10 year moderate-risk investor with an emergency fund: core = equity mutual funds (active and index, S tier); next PPF and debt funds (A); then FD, direct stocks, G-secs, real estate (B); gold, REITs, NPS limited use (C); avoid F&O, crypto, intraday (D)
   - Type: investing
   - Market: Indian asset classes
   - Timeframe: 7-10 years
   - Entry: No timing given
   - Stop: n/a
   - Exit/Target: number not given
   - Conditions/filters: Allocation weights number not given; investor has emergency fund and moderate risk appetite
   - Data needed to test: other: Nifty 50/500 TRI, MF NAV, FD rate history, PPF rate history, G-sec yields, INR gold price, housing price index, CPI
   - Testable on history: partly
   - Speaker's claim (if any): Equity MFs and index funds are the best long-term wealth creators on returns, safety, liquidity, simplicity and tax
   - Clarity: medium
2. **Rule:** FD post-tax real return is near zero: a 7% FD in the 30% slab gives about 4.9% after tax (incl. cess) vs about 5% inflation
   - Type: macro
   - Market: Indian bank fixed deposits
   - Timeframe: 7-10 years
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: Premature break = lower rate or penalty
   - Conditions/filters: 30% tax slab; DICGC cover ₹5 lakh per depositor per bank
   - Data needed to test: other: FD rate history, CPI inflation, tax slabs
   - Testable on history: yes
   - Speaker's claim (if any): Purchasing power practically does not grow
   - Clarity: high
3. **Rule:** Gold can go nowhere for years and then surge: Indian gold averaged only about ₹30,000-31,000 per 10 g from 2012-13 to 2018-19 (no growth for ~6 years), then very strong returns in 2024 and 2025; use gold for diversification, not as the main wealth engine
   - Type: investing
   - Market: Gold in INR (physical, gold ETF, MCX gold)
   - Timeframe: Multi-year
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: LTCG 12.5% after 12 months (ETF) or 24 months (physical)
   - Data needed to test: daily OHLC (INR gold price)
   - Testable on history: yes
   - Speaker's claim (if any): ~6 years of practically zero growth 2012-13 to 2018-19; strong 2024-2025
   - Clarity: high
4. **Rule:** Gold tends to hold up comparatively well during stock-market corrections and economic uncertainty (not guaranteed)
   - Type: macro
   - Market: Gold in INR vs Nifty
   - Timeframe: During equity corrections (size of correction number not given)
   - Entry: number not given
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Correction threshold number not given
   - Data needed to test: daily OHLC (INR gold, Nifty)
   - Testable on history: yes
   - Speaker's claim (if any): Gold may perform comparatively well in corrections
   - Clarity: medium
5. **Rule:** Bond prices fall when market yields rise: a 7% coupon bond loses value when similar bonds yield 8%; Indian G-secs have historically yielded 6-8% p.a.; holding to maturity avoids the price risk
   - Type: macro
   - Market: Indian G-secs, gilt funds, debt funds
   - Timeframe: Until maturity
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: Hold to maturity to avoid interest-rate risk
   - Conditions/filters: Central government rupee bonds: near-zero credit risk
   - Data needed to test: other: G-sec yield history, gilt fund NAV
   - Testable on history: yes
   - Speaker's claim (if any): Historical G-sec yields 6-8% p.a.
   - Clarity: high
6. **Rule:** Residential real estate total return is only about 7-8% p.a.: rental yield 2-3% plus average capital appreciation about 5% even in good cities
   - Type: investing
   - Market: Indian residential property
   - Timeframe: Long term
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: Selling can take months; LTCG 12.5% after 24 months without indexation (pre-23 Jul 2024 purchases may choose 20% with indexation)
   - Conditions/filters: Commercial may yield more but has vacancy risk
   - Data needed to test: other: housing price index (e.g. RBI HPI / NHB Residex), rental yield data
   - Testable on history: partly
   - Speaker's claim (if any): Total residential return ~7-8% p.a.
   - Clarity: medium
7. **Rule:** Most active equity funds in each category beat their benchmark over the last 5 years, especially mid cap and small cap; but expense ratios are higher and picking consistent winners is hard
   - Type: investing
   - Market: Indian active equity mutual funds
   - Timeframe: 5-year trailing
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Compare each fund with its category benchmark TRI
   - Data needed to test: other: MF NAV history, benchmark TRI, expense ratios
   - Testable on history: yes
   - Speaker's claim (if any): Majority of active funds outperformed over the last 5 years, esp. mid/small cap (exact figures only in on-screen table)
   - Clarity: medium
8. **Rule:** Index funds/ETFs (e.g. Nifty 50) track rather than beat the index; their lower expense ratio makes a significant difference to the long-term corpus
   - Type: investing
   - Market: Indian index funds and ETFs
   - Timeframe: Long term
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Size of expense-ratio gap number not given
   - Data needed to test: other: index fund NAV, index TRI, expense ratios
   - Testable on history: yes
   - Speaker's claim (if any): Low cost has a significant long-term impact on corpus
   - Clarity: medium
9. **Rule:** Apply Indian tax rules in net-return backtests: listed equity STCG 20% (held <12 months), LTCG 12.5% on gains above ₹1.25 lakh (held >12 months); gold ETF LTCG 12.5% after 12 months, physical gold after 24 months; property LTCG 12.5% after 24 months; FD and G-sec interest and post-April-2023 specified debt fund gains at slab; PPF fully tax-free
   - Type: other (backtest input)
   - Market: Indian investments
   - Timeframe: n/a
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Surcharge excluded; cess applies
   - Data needed to test: other: tax rules
   - Testable on history: yes
   - Speaker's claim (if any): none
   - Clarity: high
10. **Rule:** Avoid F&O, intraday and crypto for long-term wealth; SEBI study: about 88% of individual F&O traders made net losses in FY25-26, combined losses above ₹91,000 crore
   - Type: other
   - Market: Indian F&O; crypto
   - Timeframe: n/a
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: none
   - Data needed to test: other: SEBI study
   - Testable on history: no
   - Speaker's claim (if any): 88% net losers; losses above ₹91,000 crore (numbers as heard; transcript may be wrong)
   - Clarity: high

**C. Forecasts / claims to track later**

- No price forecasts or market targets.
- Claims to verify: SEBI F&O study (88% loss-makers, >₹91,000 crore losses in FY25-26, as heard).
- Claim: majority of active equity funds beat benchmarks over the last 5 years, especially mid/small cap.
- Claim: Indian gold flat at ~₹30,000-31,000 per 10 g from 2012-13 to 2018-19; strong in 2024-2025.
- Claim: residential real estate total return ~7-8% p.a.; G-sec yields 6-8% historically; 7% FD = ~4.9% post-tax in 30% slab.

**D. Own comment**

- Best used as an input sheet for post-tax, inflation-adjusted asset comparisons: the tax rates and holding-period cutoffs are precise.
- No timing and no allocation weights, so the tier list itself cannot be backtested as a portfolio; we would need to choose weights ourselves.
- 'Most active funds beat benchmark over 5 years' is very window-dependent (it was a mid/small cap boom); test across many rolling 5-year windows, not just one.
- The F&O loss figures should be checked directly against SEBI's published study, since captions often garble numbers.

---

### Video 3: D-Mart Is Growing. So Why Are Investors Losing Money? Case Study | Angel One | https://www.youtube.com/watch?v=WEd7cYZi9aY

Date of video: Not given. Uses end-October 2026 price and September 2026 store count, so about November 2026.

**Useful: PARTLY - single-stock fundamental case study (Avenue Supermarts / DMart). Gives a general, testable lesson (high valuation + sharp growth slowdown = de-rating even while profits grow) and specific retail metrics to track.**


**A. Detailed notes**

1. IPO in 2017 at issue price ₹299; rose more than 100% on listing day; peaked around ₹5,900 in October 2021.
2. CLAIM: ₹1 lakh invested 5 years ago would be only about ₹54,000 by end of October 2026, a loss of about 46%. In roughly the same period stores grew from 284 to 518.
3. Thesis 'two walls': (a) quick commerce (Blinkit, Zepto, Instamart) taking urban, higher-spending customers who pay extra for convenience; (b) price-conscious India where kirana stores and value retailers (Vishal Mega Mart, V-Mart) compete on discounts. DMart is squeezed in the middle.
4. Quick commerce market about $1 bn in H1 2023 -> about $9 bn in H1 2026; monthly customers 80 lakh -> more than 6 crore.
5. Like-for-like (LFL) growth = sales growth of stores operating at least 24 months (new stores excluded): 24.2% in FY23 -> about 8% / 8.1% in 2026.
6. Habit change: one big monthly basket trip is being split into many small quick-commerce orders. DMart's model is EDLC/EDLP (everyday low cost, everyday low price): bulk buying, better supplier prices, low operating cost, cheap prices.
7. DMart Ready (online grocery) started in 2014, years before Zepto; still only one city in 2016-17; cut from 19 cities last year to 11 now. FY26 DMart Ready revenue ₹4,094 crore with a loss of about ₹300 crore.
8. Dark stores: Blinkit 2,751 by September; Swiggy Instamart 1,240.
9. Management's two answers for not chasing quick commerce: (1) profitability and return on capital (listed company must grow profitably, quick commerce players have deep pockets to absorb losses); (2) unit economics (small orders carry pick-pack-deliver cost; DMart already works on thin margins and wants large baskets).
10. Average order value: Blinkit ₹500-700, Swiggy Instamart ₹600-700, DMart offline store ₹1,700. Speaker: the gap is not that large, and quick commerce order frequency can be much higher.
11. Founder R.K. Damani was a stock investor first; first store in Mumbai in 2002. Big Bazaar opened 250 stores in 10 years; DMart opened far fewer in its first 10 years (number not given). DMart called one of the world's most valuable retailers, first Indian company in the global top 32 (as heard).
12. Global store counts: Walmart 10,800+, Aldi 14,000+, Costco 900+ warehouses; DMart only 518 stores by September 2026.
13. India total retail market FY24 about ₹91 lakh crore; organised retail share only 12% (₹88 of every ₹100 spent outside organised retail).
14. Cluster-based expansion: strengthen presence where already operating rather than opening randomly in new markets.
15. Mature stores in Mumbai and Bangalore already run at high footfall. Revenue per sq ft about ₹31,000 in 2023 -> about ₹33,000 in FY26, while stores went from 324 to 500 and retail area from 13.4 to 20.6 million sq ft: much more space added, productivity did not rise at the same speed.
16. Tier 2/3 competition: DMart gets about 78% of revenue from food and non-food FMCG; Vishal Mega Mart about 78% from private brands (as heard); about 79% from apparel for the other value retailer (transcript says 'DMart' here, most likely V-Mart; transcript may be wrong).
17. Standalone revenue about ₹41,800 crore in FY23 -> about ₹66,000 crore in FY26. Revenue growth slowed from about 38% (2023) to about 16%; net profit growth slowed from 58% to 10%.
18. Core lesson: a very high valuation pays for expected future profits. In 2021 investors expected very high growth; when growth slowed they were no longer willing to pay that multiple, so the stock fell even though sales and profits kept rising.
19. Latest Q2 (FY27): standalone revenue about ₹19,000 crore, +18%; net profit +7.6%; LFL improved to 9.5%.
20. Strategy changes: historically owned store properties, now also uses leased stores. Leadership change: Neville (Noronha) led about two decades; Anshul Asawa took over in April 2026 (about 30 years at Unilever). Aim: keep low-cost model while improving technology, operations and online customer experience.
21. Quick commerce profitability doubts: Getir (Turkey) once valued at $12 bn, expanded to UK, Germany, France, Italy, US, then exited many markets in 2023-2024. September quarter: Swiggy Instamart adjusted EBITDA loss ₹895 crore; Blinkit adjusted EBITDA positive ₹184 crore.
22. DMart consolidated FY26 net profit about ₹2,970 crore.

**B. Rules**

1. **Rule:** Growth-deceleration de-rating: a stock trading at a very high valuation underperforms when revenue growth and profit growth slow sharply (example: revenue growth 38% -> 16%, profit growth 58% -> 10%), even while absolute sales and profits keep rising
   - Type: investing (avoid / exit rule)
   - Market: Indian stocks (example: Avenue Supermarts / DMart)
   - Timeframe: Multi-year, checked yearly or quarterly
   - Entry: None given (rule is for avoiding or exiting)
   - Stop: number not given
   - Exit/Target: Exit/avoid when growth decelerates sharply from high levels while valuation is high (thresholds number not given)
   - Conditions/filters: High P/E (number not given); YoY revenue and net profit growth both falling sharply
   - Data needed to test: daily OHLC; fundamentals (quarterly/annual revenue, net profit, P/E history)
   - Testable on history: yes
   - Speaker's claim (if any): DMart fell ~46% over 5 years (₹1 lakh -> ~₹54,000) while stores rose 284 -> 518
   - Clarity: medium
2. **Rule:** For retail stocks track like-for-like (stores >= 24 months) sales growth: a sharp LFL slowdown (24.2% -> ~8%) is a warning sign; an LFL pick-up (to 9.5%) may be an early improvement sign
   - Type: investing
   - Market: Indian retail stocks (DMart and peers)
   - Timeframe: Quarterly
   - Entry: number not given
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: LFL definition: stores open at least 24 months, new stores excluded
   - Data needed to test: fundamentals (quarterly LFL from company disclosures); daily OHLC
   - Testable on history: partly
   - Speaker's claim (if any): LFL fell from 24.2% (FY23) to ~8.1% (2026), latest quarter 9.5%
   - Clarity: medium
3. **Rule:** Space growth vs productivity: when retail area grows much faster (13.4 -> 20.6 mn sq ft) than revenue per sq ft (₹31,000 -> ₹33,000), expect slowing growth and valuation pressure
   - Type: investing
   - Market: Indian retail stocks
   - Timeframe: Annual
   - Entry: number not given
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: Threshold for 'much faster' number not given
   - Data needed to test: fundamentals (annual reports: retail area, revenue per sq ft); daily OHLC
   - Testable on history: partly
   - Speaker's claim (if any): DMart added space far faster than productivity rose
   - Clarity: medium
4. **Rule:** Verify claim: ₹1 lakh invested in DMart about 5 years before end-October 2026 (near the Oct 2021 peak ~₹5,900) was worth about ₹54,000 at end-October 2026 (-46%)
   - Type: other (claim check)
   - Market: NSE: Avenue Supermarts (DMART)
   - Timeframe: Oct 2021 to Oct 2026
   - Entry: Buy ~Oct 2021
   - Stop: none
   - Exit/Target: Value at end-Oct 2026
   - Conditions/filters: none
   - Data needed to test: daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): -46% over 5 years
   - Clarity: high
5. **Rule:** Quick-commerce disruption theme: offline grocery / hypermarket stocks lose growth as quick commerce scales (market ~$1 bn H1 2023 -> ~$9 bn H1 2026; users 80 lakh -> 6 crore+)
   - Type: macro (sector theme)
   - Market: Indian retail: DMart vs quick-commerce listed players (Blinkit parent, Swiggy)
   - Timeframe: Multi-year
   - Entry: number not given
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: Speaker says it is too early to say which strategy wins
   - Data needed to test: daily OHLC; fundamentals; news
   - Testable on history: partly
   - Speaker's claim (if any): Quick commerce is shrinking DMart's addressable market from both sides
   - Clarity: medium

**C. Forecasts / claims to track later**

- Video date about November 2026. No price targets given.
- Track: whether DMart's LFL growth keeps improving from 9.5% (latest Q2) under new CEO Anshul Asawa (from April 2026).
- Track: DMart Ready path to profit in its 11 cities (FY26: ₹4,094 crore revenue, ~₹300 crore loss).
- Track: quick commerce profitability: Blinkit +₹184 crore adjusted EBITDA vs Swiggy Instamart -₹895 crore (September quarter).
- Open question from speaker: whether DMart's conservative strategy or aggressive quick commerce wins in the long run (speaker: too early to say).

**D. Own comment**

- The useful, general idea is 'growth slowdown at a high multiple = de-rating'; it can be tested across all NSE stocks with P/E and YoY growth data.
- Weakness: the video gives no valuation numbers (peak P/E vs now), so the thresholds for 'high valuation' and 'sharp slowdown' must be chosen by us.
- Some numbers are internally inconsistent (stores 284 -> 518 vs 324 -> 500; LFL 8% vs 8.1%), and the Vishal / V-Mart mix figures look garbled in captions.
- LFL and revenue per sq ft are not in standard price databases; they must be collected by hand from quarterly updates.

---

### Video 4: How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya | Trading Chanakya | https://www.youtube.com/watch?v=WQrmynQUFbM

Date of video: Not given in file.

**Useful: YES - gives exact RSI rules, a time-based exit, a backtest window, selection metrics, and reported results by instrument and timeframe (Nifty, BankNifty, Silver; 5-min, 15-min, daily).**


**A. Detailed notes**

1. The tool is a table on the chart that backtests 6 indicators: RSI, MACD, Supertrend, EMA, Bollinger Bands, Stochastic. For each it shows: number of signals, win rate, profit factor, average % per trade, 'market fit', and a verdict (Use / Use with caution / Avoid).
2. Backtest window: the last 1,000 candles of whichever timeframe the chart is on.
3. Exit logic: a target and a stop-loss (values number not given). If neither is hit, the trade is closed after 10 candles. The 10-candle exit can be changed in settings.
4. RSI default settings: length 14. Buy when RSI crosses above 30; sell when RSI crosses below 70; vice versa for short trades. (Wording does not make it fully clear whether the 70 cross-down closes the long or opens a short.)
5. Speaker's own alternative RSI setting: enter (long) when RSI goes above 60, exit when RSI goes below 40.
6. Settings for MACD, Supertrend, EMA, Bollinger Bands and Stochastic: number not given (tool defaults, adjustable).
7. Trade direction setting: long and short / long only / short only. Speaker prefers long only for equity and indices because their direction is mostly bullish, giving an extra edge.
8. Silver, 5-min, first run (default direction, likely long and short): verdict Use = Bollinger Bands and Stochastic; Avoid = RSI, MACD, Supertrend, EMA.
9. Silver, 5-min, long only: no indicator works.
10. BankNifty, 5-min (long only): best indicator = Bollinger Bands. RSI stats: 49 signals, 59% accuracy, profit factor 2, average +0.09% per trade. Speaker: 0.09% is far too small to cover costs; you need a higher average % per trade.
11. Nifty 50, 5-min: MACD verdict 'use', win rate good (number not given), but only 20 signals (too small a sample) and very low average % per trade.
12. Conclusion for 5-min: most indicators struggle; win % can look fine but average % per trade is too low to make money.
13. Nifty 50, 15-min: MACD OK; RSI and Stochastic 'think before using'; win rate 57%, profit factor 2 (which indicator exactly is not clear), average % per trade not good. Speaker: do a manual backtest as well.
14. BankNifty, 15-min: MACD 'can use'; profit factor fine; win rate about 57%.
15. Silver, 15-min, long only: avoid everything because silver was falling at the time. After switching to short only, MACD and a few others turn to 'use'. Lesson: the long/short setting must match the instrument's current trend.
16. Daily timeframe (first daily example; instrument appears to be silver but is not clearly stated): MACD and RSI work well, good profit factor and win rate, average % per trade 1.38% and 1.99%, which can cover costs.
17. BankNifty, daily: best match = RSI; Bollinger Bands also usable; MACD, Supertrend and the rest 'use with caution'.
18. Nifty 50, daily: Supertrend works well, MACD works well; the rest caution or avoid.
19. CLAIM: swing trading on the daily chart is relatively simple: fewer trades, higher average % per trade that covers expenses; with a few years of patience money can be made.
20. Speaker repeatedly says past results do not guarantee the future; use the table only to find a possible edge, then confirm with a manual backtest.

**B. Rules**

1. **Rule:** RSI(14) reversal: go long when RSI crosses above 30; exit when RSI crosses below 70 (short mirror: short when RSI crosses below 70, cover when it crosses above 30); time exit after 10 candles if target/stop not hit
   - Type: intraday (5-min/15-min) and swing (daily)
   - Market: Nifty 50, BankNifty, MCX Silver
   - Timeframe: 5-min, 15-min, daily
   - Entry: RSI(14) crosses up through 30 (long)
   - Stop: Stop-loss used, value number not given
   - Exit/Target: RSI crosses below 70, or target (number not given), or after 10 candles
   - Conditions/filters: Direction filter (long only / short only by trend); backtest on last 1,000 candles
   - Data needed to test: 5-min; 15-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): BankNifty 5-min: 49 signals, 59% win, PF 2, avg +0.09%/trade (too low after costs); BankNifty daily: RSI best indicator; first daily example: RSI/MACD avg 1.38-1.99%/trade
   - Clarity: high
2. **Rule:** RSI momentum variant: go long when RSI(14) crosses above 60; exit when RSI crosses below 40
   - Type: intraday / swing
   - Market: Any (example given generally)
   - Timeframe: number not given
   - Entry: RSI(14) crosses above 60
   - Stop: number not given
   - Exit/Target: RSI crosses below 40
   - Conditions/filters: none given
   - Data needed to test: 5-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): none
   - Clarity: medium
3. **Rule:** Time exit: close any indicator trade after 10 candles if neither the target nor the stop has been hit
   - Type: intraday / swing
   - Market: Nifty 50, BankNifty, MCX Silver
   - Timeframe: Any (5-min, 15-min, daily)
   - Entry: Per indicator signal
   - Stop: number not given
   - Exit/Target: Exit at close of 10th candle after entry
   - Conditions/filters: none
   - Data needed to test: 5-min; 15-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): none
   - Clarity: high
4. **Rule:** Bollinger Bands signal: best indicator on BankNifty 5-min; on Silver 5-min (long and short mode) Bollinger Bands and Stochastic were 'use'; Bollinger Bands also usable on BankNifty daily
   - Type: intraday / swing
   - Market: BankNifty, MCX Silver
   - Timeframe: 5-min, daily
   - Entry: Signal definition and settings number not given (default would need to be assumed)
   - Stop: number not given
   - Exit/Target: Target number not given; else 10-candle time exit
   - Conditions/filters: Last 1,000 candles backtest
   - Data needed to test: 5-min; daily OHLC
   - Testable on history: partly
   - Speaker's claim (if any): BB best on BankNifty 5-min
   - Clarity: low
5. **Rule:** MACD signal: 'use' on Nifty 50 and BankNifty 15-min (win ~57%, profit factor ~2); good on Nifty 50 daily and on the first daily example (avg 1.38-1.99%/trade)
   - Type: intraday / swing
   - Market: Nifty 50, BankNifty
   - Timeframe: 15-min, daily
   - Entry: MACD settings and signal definition number not given
   - Stop: number not given
   - Exit/Target: Target number not given; else 10-candle time exit
   - Conditions/filters: Last 1,000 candles backtest; on Nifty 5-min MACD had only 20 signals (too few)
   - Data needed to test: 15-min; daily OHLC
   - Testable on history: partly
   - Speaker's claim (if any): ~57% win and PF ~2 on 15-min indices
   - Clarity: low
6. **Rule:** Supertrend on Nifty 50 daily: best indicator there (together with MACD)
   - Type: swing
   - Market: Nifty 50
   - Timeframe: daily
   - Entry: Supertrend settings and signal number not given
   - Stop: number not given
   - Exit/Target: Target number not given; else 10-candle time exit
   - Conditions/filters: Last 1,000 daily candles
   - Data needed to test: daily OHLC
   - Testable on history: partly
   - Speaker's claim (if any): Supertrend works well on Nifty daily
   - Clarity: low
7. **Rule:** Direction filter: trade long only on indices and equities (structural bullish drift); when an instrument is in a downtrend (silver at the time) switch to short only
   - Type: other (filter)
   - Market: Nifty 50, BankNifty, stocks, MCX Silver
   - Timeframe: Any
   - Entry: Only signals in the allowed direction
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Trend definition number not given
   - Data needed to test: 5-min; 15-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): Long-only gives an extra edge on equity/index; silver 15-min turned from 'avoid all' (long) to MACD 'use' (short)
   - Clarity: medium
8. **Rule:** Indicator selection filter: trade an indicator on an instrument/timeframe only if its last-1,000-candle backtest shows enough signals (20 is too few), profit factor ~2 or better, win rate ~57%+, and average % per trade large enough to cover costs (0.09% too low; 1.38-1.99% good); then confirm with a manual backtest
   - Type: other (meta / walk-forward)
   - Market: Nifty 50, BankNifty, MCX Silver, stocks
   - Timeframe: 5-min, 15-min, daily
   - Entry: Pick the indicator that passes the filter
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: Minimum signal count and minimum avg % per trade: exact cutoffs number not given (only examples)
   - Data needed to test: 5-min; 15-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): Table gives an estimated edge only; no guarantee
   - Clarity: medium
9. **Rule:** Prefer daily (swing) over 5-min intraday for indicator trading: intraday average gain per trade (~0.09%) cannot cover costs, daily gives ~1.4-2% per trade
   - Type: swing
   - Market: Nifty 50, BankNifty, MCX Silver
   - Timeframe: daily vs 5-min
   - Entry: Indicator signals as above
   - Stop: number not given
   - Exit/Target: As above
   - Conditions/filters: Include brokerage, STT, slippage in test
   - Data needed to test: 5-min; daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): Daily avg 1.38-1.99% per trade vs 0.09% on BankNifty 5-min
   - Clarity: medium

**C. Forecasts / claims to track later**

- No market forecasts.
- Claims to test: BankNifty 5-min RSI(14) 30/70 = 49 signals, 59% win, PF 2, avg 0.09%/trade over last 1,000 candles (date of test not given).
- Claim: on daily charts RSI/MACD averaged 1.38-1.99% per trade.
- Claim: best indicator by chart: BankNifty 5-min = Bollinger Bands; Nifty/BankNifty 15-min = MACD; BankNifty daily = RSI; Nifty daily = Supertrend and MACD.
- Claim: long-only gives an edge on Indian indices because of their bullish drift.

**D. Own comment**

- Only RSI(14) 30/70 and 60/40 plus the 10-candle time exit are fully specified; the other five indicators have no stated settings, so defaults must be assumed.
- Picking the 'best indicator' on the last 1,000 candles is in-sample curve fitting; it must be checked walk-forward (select on one block, trade the next).
- Stops and targets are not given, and they drive win rate and profit factor heavily. Sample sizes (20-49 signals) are tiny.
- The cost argument (0.09% average per trade is too small) is the most useful practical point and is easy to verify with realistic costs.

---

### Video 5: 5 AI Stocks Are Falling Despite Strong Growth | Groww | https://www.youtube.com/watch?v=YritBQpD_Ao

Date of video: Not given. Mentions drops on 29 October and 5 November, so about November 2026 (year inferred from context).

**Useful: PARTLY - US mega-cap fundamental analysis (Nvidia, Broadcom, Vertiv, Amazon, Alphabet). No entry/exit rules, but concrete fundamental red-flag metrics (cash conversion, receivables, inventory, capex vs cash flow, margin mix) and many forecasts to track.**


**A. Detailed notes**

1. Trigger: doubts about AI economics. 29 October: Alphabet fell 12.6% in one day. 5 November: Nvidia fell 9.3%, while Nasdaq corrected roughly 5.5%. Concern: hundreds of billions of dollars of AI infrastructure spending, but timing and sustainability of returns, profits and free cash flow are uncertain.
2. Nvidia: about 23% below its 52-week high. Sells GPUs, networking equipment, complete AI systems and the CUDA software ecosystem. Customers include Microsoft Azure, Google Cloud, Oracle, CoreWeave. About 93% of latest-quarter revenue from data center.
3. Industry: global AI infrastructure spending estimated about $521 bn in 2026 -> about $1.33 tn by 2030 (about 26% CAGR). Third-party estimates put Nvidia at about 75% share of AI training and inference chips.
4. Nvidia Q2 FY27: revenue +106% to $96.2 bn; operating profit +124% to $63.7 bn; net profit +126% to $59 bn; operating margin about 66%. Added about $49.5 bn of quarterly revenue year-on-year, almost all from data center.
5. Nvidia cash conversion weaker: quarter operating cash flow $24 bn vs about $64 bn operating profit. Inventory turnover fell from 4x to 3.3x. Trade receivables jumped from about $41 bn to about $63 bn; receivables turnover down; collection days up.
6. Nvidia margins: gross margin 75% in latest quarter; management expects 71-72% by Q4, mainly due to expensive memory costs. Supply constraints may continue till FY2028. Preliminary outlook still points to about 70% revenue growth. Over the last 5 quarters, actual revenue beat the guidance midpoint by about 4-6%.
7. Nvidia risks: (1) cash conversion; (2) competition: Amazon Trainium, Google TPUs, AMD accelerators; if hyperscalers use more custom chips, Nvidia can grow yet capture a smaller share of incremental AI spend; (3) 'recent developments' as a separate management risk (details not given).
8. Broadcom: designs custom AI chips (ASICs), high-speed Ethernet networking and optical connectivity for hyperscalers. Latest quarter about 70% revenue from semiconductors, 30% from infrastructure software. Q3 FY2026 AI semiconductor revenue $16.7 bn, about 56% of total revenue. Custom chip programs with Google, Meta, OpenAI, Anthropic. External estimates: about 60% share of the custom AI ASIC design market. Logic: a workload run billions of times is cheaper and more power-efficient on a workload-specific chip than on a GPU.
9. Broadcom latest quarter: revenue +86% to $29.6 bn; adjusted operating profit +92%; adjusted net profit +95% to $16.4 bn. AI revenue +~221% and about 84% of total incremental revenue.
10. Broadcom cash conversion: CFO / reported operating profit fell from 1.22x to 0.89x, but CFO / adjusted operating profit improved from 0.69x to 0.71x. Difference is mainly accounting (non-cash amortisation and stock-comp add-backs now relatively smaller). CFO growth among the strongest of recent quarters.
11. Broadcom outlook: management targeting AI revenue of roughly $58 bn, $115 bn and $230 bn for FY2026, FY2027 and FY2028, i.e. doubling every year (caption ordering garbled; transcript may be wrong).
12. Broadcom risks: (1) customer-financing exposure: earlier AI financing backstop could reach about $29 bn, which is 121% of its $24 bn cash (not current debt; losses if a customer defaults and equipment resale value is weak). October: $63 bn financing structure announced for Anthropic in which Broadcom provides residual value support; reported senior financing portion about $43.5 bn. (2) Mix dilutes margins: semiconductor gross margin about 67% vs infrastructure software about 94%; AI revenue mix 49% -> 56% -> about 62% in Q4; consolidated gross margin guided 77.1% -> 75% -> about 73%.
13. Vertiv: power backup, switchgear, cooling systems, liquid cooling, racks and monitoring services for data centers. Latest quarter about 83% revenue from products, 17% from services and spares; annually about 85% of revenue from data center customers. Management estimates served market about $75 bn, growing about 16-18% CAGR over 2025-2030. Claims market leadership in thermal management and large UPS.
14. Vertiv latest quarter: revenue +61% to $4.31 bn; operating profit +90% to $984 mn; net profit +92% to $765 mn. About 55 percentage points of the growth was organic (not acquisition-driven). Adjusted operating margin 22.3% -> 25.2%. Full-year revenue guidance $14-14.65 bn; organic order growth 100%+; order visibility extending to 12-18 months.
15. Vertiv risks: (1) cash flow quality: first 9 months operating cash flow $2.66 bn, of which about $2.31 bn came from customer advances; inventory +126%, receivables +41%. (2) Product execution: analysts raised compressor failures and UPS overheating on the Q3 call; management said things improved but did not disclose failure rates. (3) Competition: Eaton acquired Boyd Thermal, Schneider Electric acquired Motivair (heard as 'Motive Ware'), both expanding liquid cooling. (4) 800V DC architecture transition carries customer validation risk; broader deployment expected only around 2028.
16. Amazon: AWS about 23% of revenue but about 63% of group operating profit. Anthropic and OpenAI have signed multi-year AWS infrastructure commitments. Cloud market share: AWS about 26% (caption says it fell from 29% last year), Microsoft about 19%, Google about 16%.
17. Amazon latest quarter: revenue +12% to $202 bn; operating profit +61% to $28.1 bn; adjusting for last year's settlement and severance charges, underlying operating profit growth closer to 29%. AWS revenue +39% to $46 bn; AWS operating profit almost $17.8 bn.
18. Amazon cash flow: trailing operating cash flow $168 bn vs net capex $211 bn, so free cash flow about -$42 bn. Management expects about $220 bn capex in 2026 and 2027 spending could be even higher. Watch: capex growth vs operating cash flow and actual infrastructure utilisation.
19. Alphabet: present across the AI value chain (TPUs, data centers, Gemini, Google Cloud, Search, YouTube, enterprise AI tools). About 75.5% of latest-quarter revenue from Google Services (Search, YouTube, subscriptions), rest from Google Cloud.
20. Alphabet latest quarter: Google Cloud revenue +103% to $30.7 bn; about 62% of incremental revenue came from cloud; Google cloud share improved from about 13% to 16% (AWS 26%). Total revenue +25% to $127.6 bn; operating profit +30% to $40.6 bn; reported net profit -24%, mainly due to investment valuation losses, not operations. Cloud backlog about $561 bn, more than half expected to convert within 2 years (backlog is not cash collected).
21. Alphabet concerns: Search growth slowed from 17% in Q2 to 12% in Q3; management says currency was the largest driver, plus lower AI Mode monetisation and advertiser spending changes. Q3 operating cash flow -13% to $42.3 bn while capex reached $51.4 bn, so free cash flow about negative '9 million' as heard (numbers imply about -$9.1 bn; transcript may be wrong). 2026 capex guidance '195-205 million' as heard (likely $195-205 bn; transcript may be wrong), more than double 2025, with another significant increase in 2027.

**B. Rules**

1. **Rule:** Cash-conversion red flag: when operating cash flow falls far below operating profit (Nvidia: OCF $24 bn vs op profit ~$64 bn) and receivables/inventory grow faster than revenue (receivables $41 bn -> $63 bn; inventory turnover 4x -> 3.3x), treat the stock as higher de-rating risk even with strong growth
   - Type: investing (risk flag)
   - Market: US stocks (example AI names: NVDA, AVGO, VRT, AMZN, GOOGL)
   - Timeframe: Quarterly
   - Entry: None given
   - Stop: None given
   - Exit/Target: None given (risk flag only)
   - Conditions/filters: Falling OCF / operating profit; rising receivable days; falling inventory turnover (cutoffs number not given)
   - Data needed to test: fundamentals (quarterly cash flow, receivables, inventory); daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): These are the key watch points for AI stocks
   - Clarity: medium
2. **Rule:** Negative free cash flow from capex above operating cash flow is a risk flag for heavy AI spenders (Amazon trailing OCF $168 bn vs net capex $211 bn = FCF ~-$42 bn; Alphabet Q3 OCF $42.3 bn vs capex $51.4 bn)
   - Type: investing (risk flag)
   - Market: US mega caps (AMZN, GOOGL, others)
   - Timeframe: Quarterly / trailing 12 months
   - Entry: None given
   - Stop: None given
   - Exit/Target: None given (risk flag only)
   - Conditions/filters: Capex > OCF; capex guidance rising (Amazon ~$220 bn 2026; Alphabet 195-205 for 2026, unit as heard 'million')
   - Data needed to test: fundamentals (cash flow statements); daily OHLC
   - Testable on history: yes
   - Speaker's claim (if any): Whether capex converts to sustainable FCF is the core question
   - Clarity: medium
3. **Rule:** Guidance-beat persistence: Nvidia's actual quarterly revenue beat the guidance midpoint by about 4-6% in each of the last 5 quarters
   - Type: investing (earnings event)
   - Market: US: NVDA
   - Timeframe: Quarterly
   - Entry: None given
   - Stop: None given
   - Exit/Target: None given
   - Conditions/filters: Compare reported revenue vs prior-quarter guidance midpoint
   - Data needed to test: fundamentals (guidance and reported revenue); daily OHLC around results
   - Testable on history: yes
   - Speaker's claim (if any): Beat midpoint by ~4-6% over last 5 quarters
   - Clarity: high
4. **Rule:** Margin dilution from mix shift: when the lower-margin segment's share rises, consolidated gross margin falls (Broadcom semis GM ~67% vs software ~94%; AI mix 49% -> 56% -> ~62%; GM 77.1% -> 75% -> ~73%)
   - Type: investing
   - Market: US: AVGO (general principle)
   - Timeframe: Quarterly
   - Entry: None given
   - Stop: None given
   - Exit/Target: None given
   - Conditions/filters: Segment mix and segment margins
   - Data needed to test: fundamentals (segment revenue and margins)
   - Testable on history: yes
   - Speaker's claim (if any): Consolidated GM to fall to ~73%
   - Clarity: high
5. **Rule:** Cash-flow quality check: operating cash flow driven mainly by customer advances, with inventory and receivables jumping, is lower quality (Vertiv 9M OCF $2.66 bn, ~$2.31 bn from advances; inventory +126%, receivables +41%)
   - Type: investing (risk flag)
   - Market: US: VRT (general principle)
   - Timeframe: Quarterly / 9 months
   - Entry: None given
   - Stop: None given
   - Exit/Target: None given
   - Conditions/filters: Share of OCF from customer advances; inventory and receivable growth vs revenue growth
   - Data needed to test: fundamentals (cash flow detail, balance sheet)
   - Testable on history: partly
   - Speaker's claim (if any): Key watch point for Vertiv
   - Clarity: medium
6. **Rule:** Event record only (no rule given by speaker): single-day shocks in AI mega caps: Alphabet -12.6% on 29 Oct, Nvidia -9.3% on 5 Nov, Nasdaq ~-5.5% correction, Nvidia ~23% below 52-week high
   - Type: other (event data)
   - Market: US: GOOGL, NVDA, Nasdaq
   - Timeframe: daily
   - Entry: Speaker gave no entry rule
   - Stop: number not given
   - Exit/Target: number not given
   - Conditions/filters: none
   - Data needed to test: daily OHLC; news
   - Testable on history: partly
   - Speaker's claim (if any): Drops reflect a reset of expectations on AI capex returns
   - Clarity: low

**C. Forecasts / claims to track later**

- Video date about November 2026.
- Global AI infrastructure spending: ~$521 bn (2026) -> ~$1.33 tn (2030), ~26% CAGR (third-party estimate).
- Nvidia: gross margin to fall from 75% to 71-72% by Q4; supply constraints may last until FY2028; preliminary outlook ~70% revenue growth (period not clearly stated).
- Broadcom: AI revenue targets roughly $58 bn / $115 bn / $230 bn for FY2026 / FY2027 / FY2028 (as heard); AI mix ~62% in Q4; consolidated gross margin ~73%.
- Vertiv: FY revenue $14-14.65 bn; organic orders +100%+; order visibility 12-18 months; served market ~$75 bn growing 16-18% CAGR 2025-2030; broader 800V DC deployment ~2028.
- Amazon: ~$220 bn capex in 2026; 2027 possibly higher.
- Alphabet: 2026 capex 195-205 ('million' as heard, likely billion), more than double 2025, significant increase again in 2027; more than half of ~$561 bn cloud backlog to convert within 2 years.

**D. Own comment**

- Not a trading video, but a good checklist for a quantitative 'quality of growth' screen: OCF/operating profit, receivable days, inventory turns, capex vs OCF, mix-driven margin change.
- These flags resemble the well-known accruals effect (earnings not backed by cash tend to underperform), so they are worth testing on US data.
- Weakness: the video does not show that these flags actually came before the drops; the selloffs may have been driven by macro AI-capex sentiment instead.
- Several captions have unit errors (Alphabet FCF and capex said in 'million'), and Broadcom's AI targets are garbled.

---

### Video 6: Why Mutual Funds are necessary? Finology Academy of Mutual Funds Ep 1 | Pranjal Kamra | https://www.youtube.com/watch?v=_d9jPI7ZX5Q

Date of video: Not given in file.

**Useful: PARTLY (low) - introductory explainer on why mutual funds exist and how units/NAV/expense ratio work. Only a couple of macro numbers and one fund-selection condition are worth keeping.**


**A. Detailed notes**

1. Inflation: some economists say 2-4% inflation is needed; Indian government data shows about 5-6% (heard as '5. 6%'); speaker assumes at least 6% in India, possibly 0.5-1% higher for some items.
2. So investments must return at least 6% after tax just to stay where you are, before any real growth.
3. FD: gives about 7%; after tax about 6% or lower depending on slab, so at best it keeps pace with inflation and does not grow real wealth.
4. Three passive ways to beat inflation: gold, real estate, equity. Mutual funds can also be used to invest in gold, so gold is not an alternative to mutual funds.
5. At 6% inflation prices roughly double every 12 years. Monthly expense example (digits dropped in captions): '₹400' -> '₹80,000' after 12 years -> '₹1.5 lakh+' after 24 years -> more after 36 years, around retirement for a 30-year-old (most likely ₹40,000 -> ₹80,000 -> ₹1.6 lakh -> ₹3.2 lakh; transcript may be wrong).
6. Stocks have high growth but high variance: Kingfisher and Jet Airways went to zero, while Wipro and '... Motors' (heard as 'होश मोटर्स', name unclear; transcript may be wrong) turned a small amount into hundreds of crores over about 40 years (as heard: ₹100 -> ₹1,800 crore in 40 years; transcript may be wrong).
7. Why pooling works: experts charge high fees; 100 investors pooling ₹2 lakh each = ₹2 crore, a ₹2 lakh fee = 1% of assets, affordable for each. This fee is the expense ratio / TER.
8. Condition stated: if two funds in the same category perform about the same, the one with the lower expense ratio is better (one factor among several, not the only one).
9. Units and NAV: fractional shares are not allowed in India, so investors get fund units (like tokens). NAV = value of one unit; total units = AUM / NAV. Example numbers partly missing in captions (pool of ₹2 crore, NAV set at ₹1 lakh = 200 units). Every investor gets the same % return regardless of amount invested.

**B. Rules**

1. **Rule:** Assume Indian inflation of about 6%; any investment must beat ~6% after tax to preserve purchasing power; a 7% FD roughly only matches inflation after tax; prices double about every 12 years
   - Type: macro
   - Market: India (CPI, FDs)
   - Timeframe: Long term
   - Entry: n/a
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Tax slab dependent
   - Data needed to test: other: CPI history, FD rate history
   - Testable on history: yes
   - Speaker's claim (if any): Inflation at least ~6%; FD post-tax ~6% or lower
   - Clarity: medium
2. **Rule:** Between two funds in the same category with similar performance, choose the one with the lower expense ratio (TER)
   - Type: investing
   - Market: Indian mutual funds
   - Timeframe: Long term
   - Entry: Pick the lower-TER fund among similar performers
   - Stop: n/a
   - Exit/Target: n/a
   - Conditions/filters: Same category; similar past performance (similarity threshold number not given)
   - Data needed to test: other: MF NAV history, TER history
   - Testable on history: yes
   - Speaker's claim (if any): Lower fee is better, one factor among several
   - Clarity: medium

**C. Forecasts / claims to track later**

- No forecasts. Claim: Indian inflation at least ~6% (government data 5-6%).

**D. Own comment**

- Purely introductory; nothing new for a trading program. The 6% inflation and 'doubling every 12 years' (rule of 72) are standard.
- Many example numbers in the captions lost digits, so the illustrative amounts are unreliable.
- The lower-TER condition is easy to test within categories (does lower TER predict better future net returns?).

---

## 1. Top 10 most promising rules across all videos

1. **RSI(14) 30/70 reversal with 10-candle time exit (Video 4, rule 1)** [WQrmynQUFbM]: The only fully specified price rule in the batch; quick to code on Nifty, BankNifty and Silver across 5-min, 15-min and daily, and the speaker's stats (49 signals, 59% win, PF 2, 0.09%/trade) give a direct check.
2. **Indicator selection filter on last 1,000 candles (Video 4, rule 8)** [WQrmynQUFbM]: Turns 'find the indicator that fits this chart' into a walk-forward test: does picking the best indicator on one block still work on the next block?
3. **Daily beats 5-min because of cost per trade (Video 4, rule 9)** [WQrmynQUFbM]: Clear numeric claim (0.09% vs 1.38-1.99% average per trade) that can be checked with realistic brokerage, STT and slippage.
4. **Long-only direction filter on indices (Video 4, rule 7)** [WQrmynQUFbM]: Simple A/B test (long only vs both sides vs short only) on the same signals; tells us how much of any edge is just index drift.
5. **RSI(14) 60/40 momentum variant (Video 4, rule 2)** [WQrmynQUFbM]: Fully specified and the opposite logic of the 30/70 rule, so testing both shows whether Indian indices reward mean reversion or momentum on each timeframe.
6. **High valuation + sharp growth slowdown = de-rating (Video 3, rule 1)** [WEd7cYZi9aY]: Generalisable cross-sectional rule for NSE stocks using P/E and YoY revenue/profit growth; useful as an exit/avoid filter for any long portfolio.
7. **Cash-conversion red flag (Video 5, rule 1)** [YritBQpD_Ao]: OCF vs operating profit plus receivable/inventory build-up is a measurable, accruals-style screen that can be backtested on US (and Indian) quarterly data.
8. **Capex above operating cash flow (negative FCF) flag (Video 5, rule 2)** [YritBQpD_Ao]: Directly relevant to the current AI-capex cycle; easy to compute from cash flow statements and test against forward returns.
9. **25-30 stocks capture most diversification (Video 1, rule 3)** [UAZ8pZhCntU]: Simple simulation on NSE data; result sets the position count for any stock-portfolio strategy we test.
10. **Most active funds beat benchmark over 5 years, esp. mid/small cap (Video 2, rule 7)** [Us_S4nggyro]: Directly decides active vs index for the mutual fund part of the portfolio; testable across many rolling 5-year windows with NAV vs TRI data.

## 2. All rules (CSV)

```csv
video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),"Classify Indian stocks by full market-cap rank: rank 1-100 = large cap, 101-250 = mid cap, 251 onward = small cap; use these buckets to build category proxy portfolios and benchmarks",investing (data definition),Indian listed equities,Re-ranking frequency number not given,n/a (classification rule),n/a,n/a,Market cap = total shares x price; no micro/nano-cap bucket for MF purposes,daily OHLC; other: shares outstanding history,yes,none,high
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),"Replicate SEBI category mandates: large cap fund >=80% of AUM in top 100; mid cap >=65% in rank 101-250; small cap >=65% in rank 251+; multi cap >=25% each in large, mid and small (75% fixed, 25% flexible); flexi cap >=65% in equity of any cap (up to 35% cash/debt); focused fund max 30 stocks",investing,Indian equity mutual funds,Ongoing (rebalance frequency number not given),Build a synthetic portfolio that meets the category floor percentages,n/a,n/a,Cap buckets as defined in rule 1,"daily OHLC; other: shares outstanding, MF NAV history, fund portfolio disclosures",yes,none (regulatory definitions),high
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),"Hold about 25-30 stocks spread across different sectors; beyond 25-30 well-diversified stocks, extra stocks add no meaningful diversification benefit",investing,Indian equities (NSE),Long term (holding period number not given),Buy 25-30 stocks from different sectors (stock selection method not given),number not given,number not given,"Stocks must come from different sectors; with 30 stocks, 1-2 winners should still move the portfolio meaningfully",daily OHLC (broad stock universe); other: sector classification,yes,'Multiple scientific reports' show diversification benefit stops increasing after 25-30 stocks,medium
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),"Prefer broad-mandate funds (flexi cap, focused) over narrow-mandate funds (sector, thematic, value); the broader the mandate, the easier it is for the manager to outperform",investing,Indian equity mutual funds,Long term (number not given),Invest in flexi cap / focused category funds,n/a,number not given,No numeric filter given,"other: MF NAV history by category, benchmark TRI",yes,Broader mandate = easier to outperform,medium
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),"Avoid sector/thematic funds: they rise much more in good phases but fall much harder in bad phases, and a sector can stay down for 2-5 years",investing,"Indian sector/thematic MFs and sector indices (pharma, IT, FMCG; AI, solar, EV themes)",Multi-year (2-5 years mentioned),n/a (avoidance rule),n/a,n/a,Compare against diversified flexi cap funds / broad index,daily OHLC (sector indices); other: MF NAV history,yes,Sector funds get hit very hard in falls; underperformance can last 2-5 years,medium
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),Use ELSS (3-year lock-in) as a forced-discipline equity holding; expected returns similar to comparable large / large-mid funds with the same strategy,investing,Indian ELSS funds,Minimum 3 years (lock-in),Entry timing not given,None possible (money locked for 3 years),After 3-year lock-in (exit rule beyond that not given),Old tax regime: 80C deduction up to ₹1.5 lakh; new regime: no deduction; other funds can be exited anytime with ~1% exit load,other: MF NAV history (rolling 3-year returns),partly,ELSS performs like similar-strategy funds; category becoming less relevant under the new tax regime,medium
UAZ8pZhCntU,Title not given in file (topic: types of equity mutual funds explained),Treat 'value' category funds with caution: SEBI has no hard definition of value and some value funds hold expensive growth stocks; check the actual valuation of holdings,investing,Indian value / contrarian MFs,n/a,n/a,n/a,n/a,Valuation threshold number not given,"fundamentals (P/E, P/B of holdings); other: fund portfolio disclosures, MF NAV",partly,Value category is often a disguised flexi cap,low
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),"For a 7-10 year moderate-risk investor with an emergency fund: core = equity mutual funds (active and index, S tier); next PPF and debt funds (A); then FD, direct stocks, G-secs, real estate (B); gold, REITs, NPS limited use (C); avoid F&O, crypto, intraday (D)",investing,Indian asset classes,7-10 years,No timing given,n/a,number not given,Allocation weights number not given; investor has emergency fund and moderate risk appetite,"other: Nifty 50/500 TRI, MF NAV, FD rate history, PPF rate history, G-sec yields, INR gold price, housing price index, CPI",partly,"Equity MFs and index funds are the best long-term wealth creators on returns, safety, liquidity, simplicity and tax",medium
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),FD post-tax real return is near zero: a 7% FD in the 30% slab gives about 4.9% after tax (incl. cess) vs about 5% inflation,macro,Indian bank fixed deposits,7-10 years,n/a,n/a,Premature break = lower rate or penalty,30% tax slab; DICGC cover ₹5 lakh per depositor per bank,"other: FD rate history, CPI inflation, tax slabs",yes,Purchasing power practically does not grow,high
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),"Gold can go nowhere for years and then surge: Indian gold averaged only about ₹30,000-31,000 per 10 g from 2012-13 to 2018-19 (no growth for ~6 years), then very strong returns in 2024 and 2025; use gold for diversification, not as the main wealth engine",investing,"Gold in INR (physical, gold ETF, MCX gold)",Multi-year,n/a,n/a,n/a,LTCG 12.5% after 12 months (ETF) or 24 months (physical),daily OHLC (INR gold price),yes,~6 years of practically zero growth 2012-13 to 2018-19; strong 2024-2025,high
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),Gold tends to hold up comparatively well during stock-market corrections and economic uncertainty (not guaranteed),macro,Gold in INR vs Nifty,During equity corrections (size of correction number not given),number not given,n/a,n/a,Correction threshold number not given,"daily OHLC (INR gold, Nifty)",yes,Gold may perform comparatively well in corrections,medium
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),Bond prices fall when market yields rise: a 7% coupon bond loses value when similar bonds yield 8%; Indian G-secs have historically yielded 6-8% p.a.; holding to maturity avoids the price risk,macro,"Indian G-secs, gilt funds, debt funds",Until maturity,n/a,n/a,Hold to maturity to avoid interest-rate risk,Central government rupee bonds: near-zero credit risk,"other: G-sec yield history, gilt fund NAV",yes,Historical G-sec yields 6-8% p.a.,high
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),Residential real estate total return is only about 7-8% p.a.: rental yield 2-3% plus average capital appreciation about 5% even in good cities,investing,Indian residential property,Long term,n/a,n/a,Selling can take months; LTCG 12.5% after 24 months without indexation (pre-23 Jul 2024 purchases may choose 20% with indexation),Commercial may yield more but has vacancy risk,"other: housing price index (e.g. RBI HPI / NHB Residex), rental yield data",partly,Total residential return ~7-8% p.a.,medium
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),"Most active equity funds in each category beat their benchmark over the last 5 years, especially mid cap and small cap; but expense ratios are higher and picking consistent winners is hard",investing,Indian active equity mutual funds,5-year trailing,n/a,n/a,n/a,Compare each fund with its category benchmark TRI,"other: MF NAV history, benchmark TRI, expense ratios",yes,"Majority of active funds outperformed over the last 5 years, esp. mid/small cap (exact figures only in on-screen table)",medium
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),Index funds/ETFs (e.g. Nifty 50) track rather than beat the index; their lower expense ratio makes a significant difference to the long-term corpus,investing,Indian index funds and ETFs,Long term,n/a,n/a,n/a,Size of expense-ratio gap number not given,"other: index fund NAV, index TRI, expense ratios",yes,Low cost has a significant long-term impact on corpus,medium
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),"Apply Indian tax rules in net-return backtests: listed equity STCG 20% (held <12 months), LTCG 12.5% on gains above ₹1.25 lakh (held >12 months); gold ETF LTCG 12.5% after 12 months, physical gold after 24 months; property LTCG 12.5% after 24 months; FD and G-sec interest and post-April-2023 specified debt fund gains at slab; PPF fully tax-free",other (backtest input),Indian investments,n/a,n/a,n/a,n/a,Surcharge excluded; cess applies,other: tax rules,yes,none,high
Us_S4nggyro,I Ranked 12 Investments in India (Worst to Best),"Avoid F&O, intraday and crypto for long-term wealth; SEBI study: about 88% of individual F&O traders made net losses in FY25-26, combined losses above ₹91,000 crore",other,Indian F&O; crypto,n/a,n/a,n/a,n/a,none,other: SEBI study,no,"88% net losers; losses above ₹91,000 crore (numbers as heard; transcript may be wrong)",high
WEd7cYZi9aY,D-Mart Is Growing. So Why Are Investors Losing Money? Case Study,"Growth-deceleration de-rating: a stock trading at a very high valuation underperforms when revenue growth and profit growth slow sharply (example: revenue growth 38% -> 16%, profit growth 58% -> 10%), even while absolute sales and profits keep rising",investing (avoid / exit rule),Indian stocks (example: Avenue Supermarts / DMart),"Multi-year, checked yearly or quarterly",None given (rule is for avoiding or exiting),number not given,Exit/avoid when growth decelerates sharply from high levels while valuation is high (thresholds number not given),High P/E (number not given); YoY revenue and net profit growth both falling sharply,"daily OHLC; fundamentals (quarterly/annual revenue, net profit, P/E history)",yes,"DMart fell ~46% over 5 years (₹1 lakh -> ~₹54,000) while stores rose 284 -> 518",medium
WEd7cYZi9aY,D-Mart Is Growing. So Why Are Investors Losing Money? Case Study,For retail stocks track like-for-like (stores >= 24 months) sales growth: a sharp LFL slowdown (24.2% -> ~8%) is a warning sign; an LFL pick-up (to 9.5%) may be an early improvement sign,investing,Indian retail stocks (DMart and peers),Quarterly,number not given,number not given,number not given,"LFL definition: stores open at least 24 months, new stores excluded",fundamentals (quarterly LFL from company disclosures); daily OHLC,partly,"LFL fell from 24.2% (FY23) to ~8.1% (2026), latest quarter 9.5%",medium
WEd7cYZi9aY,D-Mart Is Growing. So Why Are Investors Losing Money? Case Study,"Space growth vs productivity: when retail area grows much faster (13.4 -> 20.6 mn sq ft) than revenue per sq ft (₹31,000 -> ₹33,000), expect slowing growth and valuation pressure",investing,Indian retail stocks,Annual,number not given,number not given,number not given,Threshold for 'much faster' number not given,"fundamentals (annual reports: retail area, revenue per sq ft); daily OHLC",partly,DMart added space far faster than productivity rose,medium
WEd7cYZi9aY,D-Mart Is Growing. So Why Are Investors Losing Money? Case Study,"Verify claim: ₹1 lakh invested in DMart about 5 years before end-October 2026 (near the Oct 2021 peak ~₹5,900) was worth about ₹54,000 at end-October 2026 (-46%)",other (claim check),NSE: Avenue Supermarts (DMART),Oct 2021 to Oct 2026,Buy ~Oct 2021,none,Value at end-Oct 2026,none,daily OHLC,yes,-46% over 5 years,high
WEd7cYZi9aY,D-Mart Is Growing. So Why Are Investors Losing Money? Case Study,Quick-commerce disruption theme: offline grocery / hypermarket stocks lose growth as quick commerce scales (market ~$1 bn H1 2023 -> ~$9 bn H1 2026; users 80 lakh -> 6 crore+),macro (sector theme),"Indian retail: DMart vs quick-commerce listed players (Blinkit parent, Swiggy)",Multi-year,number not given,number not given,number not given,Speaker says it is too early to say which strategy wins,daily OHLC; fundamentals; news,partly,Quick commerce is shrinking DMart's addressable market from both sides,medium
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,"RSI(14) reversal: go long when RSI crosses above 30; exit when RSI crosses below 70 (short mirror: short when RSI crosses below 70, cover when it crosses above 30); time exit after 10 candles if target/stop not hit",intraday (5-min/15-min) and swing (daily),"Nifty 50, BankNifty, MCX Silver","5-min, 15-min, daily",RSI(14) crosses up through 30 (long),"Stop-loss used, value number not given","RSI crosses below 70, or target (number not given), or after 10 candles","Direction filter (long only / short only by trend); backtest on last 1,000 candles",5-min; 15-min; daily OHLC,yes,"BankNifty 5-min: 49 signals, 59% win, PF 2, avg +0.09%/trade (too low after costs); BankNifty daily: RSI best indicator; first daily example: RSI/MACD avg 1.38-1.99%/trade",high
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,RSI momentum variant: go long when RSI(14) crosses above 60; exit when RSI crosses below 40,intraday / swing,Any (example given generally),number not given,RSI(14) crosses above 60,number not given,RSI crosses below 40,none given,5-min; daily OHLC,yes,none,medium
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,Time exit: close any indicator trade after 10 candles if neither the target nor the stop has been hit,intraday / swing,"Nifty 50, BankNifty, MCX Silver","Any (5-min, 15-min, daily)",Per indicator signal,number not given,Exit at close of 10th candle after entry,none,5-min; 15-min; daily OHLC,yes,none,high
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,Bollinger Bands signal: best indicator on BankNifty 5-min; on Silver 5-min (long and short mode) Bollinger Bands and Stochastic were 'use'; Bollinger Bands also usable on BankNifty daily,intraday / swing,"BankNifty, MCX Silver","5-min, daily",Signal definition and settings number not given (default would need to be assumed),number not given,Target number not given; else 10-candle time exit,"Last 1,000 candles backtest",5-min; daily OHLC,partly,BB best on BankNifty 5-min,low
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,"MACD signal: 'use' on Nifty 50 and BankNifty 15-min (win ~57%, profit factor ~2); good on Nifty 50 daily and on the first daily example (avg 1.38-1.99%/trade)",intraday / swing,"Nifty 50, BankNifty","15-min, daily",MACD settings and signal definition number not given,number not given,Target number not given; else 10-candle time exit,"Last 1,000 candles backtest; on Nifty 5-min MACD had only 20 signals (too few)",15-min; daily OHLC,partly,~57% win and PF ~2 on 15-min indices,low
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,Supertrend on Nifty 50 daily: best indicator there (together with MACD),swing,Nifty 50,daily,Supertrend settings and signal number not given,number not given,Target number not given; else 10-candle time exit,"Last 1,000 daily candles",daily OHLC,partly,Supertrend works well on Nifty daily,low
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,Direction filter: trade long only on indices and equities (structural bullish drift); when an instrument is in a downtrend (silver at the time) switch to short only,other (filter),"Nifty 50, BankNifty, stocks, MCX Silver",Any,Only signals in the allowed direction,n/a,n/a,Trend definition number not given,5-min; 15-min; daily OHLC,yes,Long-only gives an extra edge on equity/index; silver 15-min turned from 'avoid all' (long) to MACD 'use' (short),medium
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,"Indicator selection filter: trade an indicator on an instrument/timeframe only if its last-1,000-candle backtest shows enough signals (20 is too few), profit factor ~2 or better, win rate ~57%+, and average % per trade large enough to cover costs (0.09% too low; 1.38-1.99% good); then confirm with a manual backtest",other (meta / walk-forward),"Nifty 50, BankNifty, MCX Silver, stocks","5-min, 15-min, daily",Pick the indicator that passes the filter,number not given,number not given,Minimum signal count and minimum avg % per trade: exact cutoffs number not given (only examples),5-min; 15-min; daily OHLC,yes,Table gives an estimated edge only; no guarantee,medium
WQrmynQUFbM,How to Check Which Indicator Profitable in Our Chart ? Trading Chanakya,"Prefer daily (swing) over 5-min intraday for indicator trading: intraday average gain per trade (~0.09%) cannot cover costs, daily gives ~1.4-2% per trade",swing,"Nifty 50, BankNifty, MCX Silver",daily vs 5-min,Indicator signals as above,number not given,As above,"Include brokerage, STT, slippage in test",5-min; daily OHLC,yes,Daily avg 1.38-1.99% per trade vs 0.09% on BankNifty 5-min,medium
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,"Cash-conversion red flag: when operating cash flow falls far below operating profit (Nvidia: OCF $24 bn vs op profit ~$64 bn) and receivables/inventory grow faster than revenue (receivables $41 bn -> $63 bn; inventory turnover 4x -> 3.3x), treat the stock as higher de-rating risk even with strong growth",investing (risk flag),"US stocks (example AI names: NVDA, AVGO, VRT, AMZN, GOOGL)",Quarterly,None given,None given,None given (risk flag only),Falling OCF / operating profit; rising receivable days; falling inventory turnover (cutoffs number not given),"fundamentals (quarterly cash flow, receivables, inventory); daily OHLC",yes,These are the key watch points for AI stocks,medium
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,Negative free cash flow from capex above operating cash flow is a risk flag for heavy AI spenders (Amazon trailing OCF $168 bn vs net capex $211 bn = FCF ~-$42 bn; Alphabet Q3 OCF $42.3 bn vs capex $51.4 bn),investing (risk flag),"US mega caps (AMZN, GOOGL, others)",Quarterly / trailing 12 months,None given,None given,None given (risk flag only),"Capex > OCF; capex guidance rising (Amazon ~$220 bn 2026; Alphabet 195-205 for 2026, unit as heard 'million')",fundamentals (cash flow statements); daily OHLC,yes,Whether capex converts to sustainable FCF is the core question,medium
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,Guidance-beat persistence: Nvidia's actual quarterly revenue beat the guidance midpoint by about 4-6% in each of the last 5 quarters,investing (earnings event),US: NVDA,Quarterly,None given,None given,None given,Compare reported revenue vs prior-quarter guidance midpoint,fundamentals (guidance and reported revenue); daily OHLC around results,yes,Beat midpoint by ~4-6% over last 5 quarters,high
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,"Margin dilution from mix shift: when the lower-margin segment's share rises, consolidated gross margin falls (Broadcom semis GM ~67% vs software ~94%; AI mix 49% -> 56% -> ~62%; GM 77.1% -> 75% -> ~73%)",investing,US: AVGO (general principle),Quarterly,None given,None given,None given,Segment mix and segment margins,fundamentals (segment revenue and margins),yes,Consolidated GM to fall to ~73%,high
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,"Cash-flow quality check: operating cash flow driven mainly by customer advances, with inventory and receivables jumping, is lower quality (Vertiv 9M OCF $2.66 bn, ~$2.31 bn from advances; inventory +126%, receivables +41%)",investing (risk flag),US: VRT (general principle),Quarterly / 9 months,None given,None given,None given,Share of OCF from customer advances; inventory and receivable growth vs revenue growth,"fundamentals (cash flow detail, balance sheet)",partly,Key watch point for Vertiv,medium
YritBQpD_Ao,5 AI Stocks Are Falling Despite Strong Growth,"Event record only (no rule given by speaker): single-day shocks in AI mega caps: Alphabet -12.6% on 29 Oct, Nvidia -9.3% on 5 Nov, Nasdaq ~-5.5% correction, Nvidia ~23% below 52-week high",other (event data),"US: GOOGL, NVDA, Nasdaq",daily,Speaker gave no entry rule,number not given,number not given,none,daily OHLC; news,partly,Drops reflect a reset of expectations on AI capex returns,low
_d9jPI7ZX5Q,Why Mutual Funds are necessary? Finology Academy of Mutual Funds Ep 1,Assume Indian inflation of about 6%; any investment must beat ~6% after tax to preserve purchasing power; a 7% FD roughly only matches inflation after tax; prices double about every 12 years,macro,"India (CPI, FDs)",Long term,n/a,n/a,n/a,Tax slab dependent,"other: CPI history, FD rate history",yes,Inflation at least ~6%; FD post-tax ~6% or lower,medium
_d9jPI7ZX5Q,Why Mutual Funds are necessary? Finology Academy of Mutual Funds Ep 1,"Between two funds in the same category with similar performance, choose the one with the lower expense ratio (TER)",investing,Indian mutual funds,Long term,Pick the lower-TER fund among similar performers,n/a,n/a,Same category; similar past performance (similarity threshold number not given),"other: MF NAV history, TER history",yes,"Lower fee is better, one factor among several",medium
```

## Self-check

- All 6 transcript files in this batch were read from the first line to the last: UAZ8pZhCntU, Us_S4nggyro, WEd7cYZi9aY, WQrmynQUFbM, YritBQpD_Ao, _d9jPI7ZX5Q.
- Every rule in the B sections is in the CSV (39 rows). Rules with numbers were re-checked against the transcripts; numbers that look garbled in captions are marked '(transcript may be wrong)' or 'as heard'.
- Promotions (courses, Telegram, broker links, WhatsApp communities, Finology 30, Fyers script download) were left out on purpose.

ALL FILES DONE: 6
