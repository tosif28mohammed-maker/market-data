# Knowledge Bank: long_term

206 नियम (duplicate हटाकर). status = test_queue; verdict = हमारे test का नतीजा. Numbers सिर्फ़ code से (study/research/rNNN).

- **AI-C62277** [जाँचा / analysis] PSU Sectoral Exclusion Filter: Screening me Public Sector Undertakings (PSUs) ko filter out karo, visheshkar Utilities, Metals & Mining, aur Capital Goods sectors me.  
  नतीजा: r065: PSU vs private in Utilities/Materials/Energy/Industrials top300: private +5.1pp/yr (2003-12 +13, 2013-20 +10) but 2021-26 PSU +18pp ahead -> analysis (regime)  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-C7791E** [जाँचा / analysis] Global Commodity & PSU Wealth Destroyer Avoidance Filter: Exclude PSU commodity/metals/mining stocks from long-term portfolio allocation  
  नतीजा: r065: same as AI-C62277 -> analysis (regime)  
  स्रोत: motilal_wcs_20_2010_15.txt
- **AI-419DA0** [जाँच बाकी] Multi-bagger Fundamental Valuation Screen: PE < 10x, P/B < 1x, P/S <= 1x, aur 5-Year Payback Ratio <= 1x par stocks buy karo  
  नतीजा: = MO-01/MO-02; data/fund only ~4 yrs annual → needs P/E history (todo)  
  स्रोत: motilal_wcs_12_2002_07.txt
- **AI-972488** [data नहीं] Domestic Revenue Dominance Filter: Export/Sales > 50% wali companies ko reject karo aur Domestic Sales > 75% wali companies me long position lo  
  नतीजा: needs segment revenue history — no data  
  स्रोत: motilal_wcs_12_2002_07.txt
- **AI-036DAC** [जाँच बाकी] Low Initial RoE Turnaround Screen: Low initial RoE (< 5%) wali blinded-market companies me position lo  
  नतीजा: = MO-12 RoE change; 4 yrs annual → partial test (todo)  
  स्रोत: motilal_wcs_12_2002_07.txt
- **AI-64AE6F** [data नहीं] Great Companies Quality Fundamental Screen: Select stocks with 10-year average Adjusted RoE > 25%, minimum annual Adjusted RoE >= 15% in every year of the last 10 years, and a rising annual RoE trend.  
  नतीजा: 10 saal fundamentals chahiye; hamare paas sirf FY2023-26 (yfinance). 4-saal wala RoE x growth test r056: koi edge nahi  
  स्रोत: motilal_wcs_13_2003_08.txt
- **AI-AD6361** [data नहीं] Gruesome Companies Avoidance Rule: Filter out and completely avoid companies with 10-year average Adjusted RoE < 10% or negative net worth.  
  नतीजा: 10 saal fundamentals chahiye; hamare paas sirf FY2023-26 (yfinance). 4-saal wala RoE x growth test r056: koi edge nahi  
  स्रोत: motilal_wcs_13_2003_08.txt
- **AI-1EDB68** [data नहीं] Fastest Wealth Creator 3-Factor Screen: Un shares ko kharido jo (1) Base Market Cap < Rs 400 Crore, (2) Base P/E < 10x, aur (3) PAT CAGR > 35% me se kam se kam 2 sharton ko poora karte hon.  
  नतीजा: Purana market-cap itihaas nahi (AI-320182 jaisa); low PE hissa r056 me: PE 0-10 +7.7% excess 12m (mean), median -8%  
  स्रोत: motilal_wcs_14_2004_09.txt
- **AI-C7BDD6** [data नहीं] Category Winner Adjusted RoCE Barrier Filter: Un consumer/brand companies ko select karo jinaka 10-Year Average Adjusted RoCE > 40%.  
  नतीजा: 10 saal fundamentals chahiye; hamare paas sirf FY2023-26 (yfinance). 4-saal wala RoE x growth test r056: koi edge nahi  
  स्रोत: motilal_wcs_14_2004_09.txt
- **AI-0DD33E** [data नहीं] Base Market Cap < Rs 5,000 Crore High Growth Size Filter: High wealth creation potential ke liye base market cap < Rs 5,000 Cr walli companies par focus karo.  
  नतीजा: Purana market-cap itihaas nahi (AI-320182 jaisa); low PE hissa r056 me: PE 0-10 +7.7% excess 12m (mean), median -8%  
  स्रोत: motilal_wcs_14_2004_09.txt
- **AI-C1CD60** [data नहीं] High RoC Cash-Rich No-Dilution Stock Filter for P/E Premium  
  नतीजा: 10 saal fundamentals chahiye; hamare paas sirf FY2023-26 (yfinance). 4-saal wala RoE x growth test r056: koi edge nahi  
  स्रोत: motilal_wcs_14_2004_09.txt
- **AI-7A9E9F** [data नहीं] Hyper-Growth Sales & PAT Momentum Screen: Buy stocks with 5-year Sales CAGR > 20% and PAT CAGR > 30%  
  नतीजा: 10 saal fundamentals chahiye; hamare paas sirf FY2023-26 (yfinance). 4-saal wala RoE x growth test r056: koi edge nahi  
  स्रोत: motilal_wcs_15_2005_10.txt
- **AI-C3DF63** [data नहीं] PEG < 1.0 High-Growth Fundamental Screening Rule: Khareedo jab Trailing P/E / 3-Year PAT CAGR < 1.0, 3-Year PAT CAGR > 20%, aur RoE > 20%  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: order.txt
- **AI-6488DA** [data नहीं] QGLP (Quality, Growth, Longevity, Price) Multi-bagger Filter: RoE > 20%, PAT Growth > 20%, Trailing P/E < 25x, Net Debt/Equity < 0.3  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: order.txt
- **AI-31989B** [data नहीं] Blue Chip Stock Selection ke liye 6-Screen Quality Filter: Un stocks me long-term position lo jo in 6 sharton ko poora karein: (1) 20 saal tak bina ruke continuous dividend payout, (2) pichle 12 saalon me se kam se kam 5  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_16_2006_11.txt
- **AI-B2AD41** [data नहीं] Potential Blue Chip 5-Factor Fundamental Screen  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_16_2006_11.txt
- **AI-40FF19** [data नहीं] Emerging Value Creator 6-Step Quantitative Screening Model: Company age < 25 years + First time RoE > 15% + PAT >= Rs 10 Crore + Non-Cyclical business + Trailing P/E <= 20x  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-7840C1** [data नहीं] Optimized Emerging Value Creator Strategy (with 3 Performance Amplifiers): Emerging Screen + High Industry Profit Pool + B2C Consumer Advantage + Top 3 Market Leadership  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-EB5EB5** [data नहीं] Enduring Value Creator 5-Step Fundamental Screen: 10 Consecutive Years RoE > 15% + 3-Year PAT CAGR > 15% + 5-Year RoE Delta > 0 + Trailing P/E <= 30x  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-8E112A** [data नहीं] Sector Overvaluation Avoidance Filter: Sector P/E > 2x Market Average P/E par long positions avoid karo; capital ko reasonable valuation (P/E ~ market average) + high PAT CAGR + high RoE wale sectors me rotate karo.  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-84C117** [data नहीं] High RoE (>30%) Earnings Longevity Rule: High earnings power (RoE > 30%) wali companies me long position lo, chahe PAT growth moderate (14-15%) hi kyon na ho.  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-47BF13** [data नहीं] PSU Long Selection Filter: Only buy PSU stocks that match private sector benchmarks with 5-year Sales CAGR >= 17%, 5-year PAT CAGR >= 24%, and RoE >= 18%.  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_19_2009_14.txt
- **AI-600B64** [data नहीं] Mega-to-Mid Dropout Avoidance Rule: Avoid or sell Top 100 Market Cap stocks that are non-leaders (ranked 4th or lower in sector revenue) or belong to cyclical sectors entering earnings deceleration.  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_20_2010_15.txt
- **AI-6DDE94** [data नहीं] Terms of Trade Working Capital Filter: Buy stocks with favorable Terms of Trade (Debtors to Creditors Ratio < 1.0)  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_20_2010_15.txt
- **AI-0944D5** [data नहीं] Commodity Cycle Squeeze Exit Rule: Sell commodity/cyclical stocks during the supply Squeeze phase when capacity utilization hits 100% and profits spike exponentially  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_20_2010_15.txt
- **AI-949ADF** [जाँचा] Modified Kelly Formula Position Sizing: Long-term stock portfolio me position size fraction f = (Up - Dq) / U ke dwara tay karo, jahan U = Expected Upside %, p = Upside Probability, D = Expected Downside %, q = Downside   
  नतीजा: Kelly sizing — inputs future-projected; skip  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-B2AF15** [जाँचा] CAP (Confidence-Adjusted Payoff) Portfolio Weight Allocation: Portfolio ke 15-20 selected stocks ko CAP score (CAP = Projected 3-5 Year Upside % x Confidence Factor 0..100%) ke आधार par descend karke weighting assign kar  
  नतीजा: CAP weight = analyst projected upside; test nahi; skip  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-6EF0EE** [data नहीं] Mini-to-Mid Market Cap Crossover Momentum Screen: Base Market Cap < Rs 2,000 Crore (Market Cap rank > 300) wale small cap stocks jinme high PAT CAGR (> 30%) aur high scalable niche ho, unhe Top 101-300 rank target ke liy  
  नतीजा: 2 Dec: size-tier के बहु-साल return हमारे u500 panel पर survivorship से बहुत फूलते (r151: deep-fall में ~4pp/साल; छोटे शेयरों में और ज़्यादा) + historical mcap/PAT नहीं → AMFI half-  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-867542** [data नहीं] Mid-to-Mega Market Cap Crossover Strategy: Market Cap Rank 101 se 300 ke beech ke mid-cap stocks jinaka 5-year PAT CAGR > 20% aur RoE > 15% ho, unhe Top 100 Mega-cap rank migration ke liye buy karo  
  नतीजा: 2 Dec: size-tier के बहु-साल return हमारे u500 panel पर survivorship से बहुत फूलते (r151: deep-fall में ~4pp/साल; छोटे शेयरों में और ज़्यादा) + historical mcap/PAT नहीं → AMFI half-  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-DB5C1C** [data नहीं] Consumer Discretionary Brand Compounding Consistency Screen: 10-saal ke track record par Consumer Discretionary brand companies (Asian Paints, Titan, Dabur) ko buy-and-hold karo jinaka 10-year Price CAGR >= 20% aur PAT C  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-A378EC** [data नहीं] Cyclical Commodities Earnings Peak Exit Rule: Metals, Mining, Oil & Gas, Capital Goods jaise cyclical sectors me earnings/commodity cycle ke peak par positions ko mandatory liquidate karo  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-933B7F** [data नहीं] 10-Year Sector-Relative RoE Moat Screening Rule: Select stocks with minimum 10-year history and Market Cap >= Rs 50 Crore whose RoE exceeds sector average RoE in at least 7 out of 10 years.  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_17_2007_12.txt
- **AI-248263** [data नहीं] CAP (Competitive Advantage Period) Moat Screening Filter: Select companies maintaining annual RoE > 15% (Cost of Equity threshold) with Favorable Strategy in a Favorable Industry (Porter Score > 2.5)  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_22_2012_17.txt
- **AI-C73CEE** [data नहीं] GAP (Growth Advantage Period) Multi-Year Earnings Momentum Filter: Buy companies with 5-Year Rolling PAT CAGR > 15% and zero annual PAT declines  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_22_2012_17.txt
- **AI-AFFA8A** [data नहीं] Porter's Five Forces Sector Selection & Exclusion Rule: Exclude sectors with total score <= 2.5; Long only in sectors with total score >= 3.0  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_22_2012_17.txt
- **AI-1FB15F** [data नहीं] CAP-GAP Confluence Outperformer Setup: Buy stocks matching CAP F-F/U-F + GAP H-H with PAT >= Rs 500 Crore  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_22_2012_17.txt
- **AI-20BD0F** [data नहीं] Cyclical vs Secular GAP Horizon & Exit Strategy: Restrict Cyclical High-GAP positions to max 5-6 years; Hold Secular High-GAP positions for 10-20 years  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_22_2012_17.txt
- **AI-D2F4FF** [data नहीं] Porter's Five Forces Sectoral Attractiveness Filter: Only select stocks from sectors with a total Industry Structure Score >= 3.5 out of 5.0.  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_23_2013_18.txt
- **AI-69F4E8** [data नहीं] Hyper-Growth Duration Exhaustion Exit Rule: Exit or reduce position in hyper-growth stocks (PAT CAGR >= 25%) when high-growth duration reaches 5 to 6 years.  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_23_2013_18.txt
- **AI-39F806** [data नहीं] Consumer-Facing Consistency Filter: For multi-year consistent wealth creation portfolios, select only consumer-facing companies (Consumer & Retail, Auto, Consumer Financials, Consumer Healthcare) and exclude B2B/cyclical  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_23_2013_18.txt
- **AI-DE5939** [data नहीं] Forensic Avoid/Sell Signal: Statutory Auditor Resignation Trigger  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_24_2014_19.txt
- **AI-52E83B** [data नहीं] Fraud & Stress Triad Filter: High Debtor Days + Anemic Tax Rate + Negative OCF Avoid Rule  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_24_2014_19.txt
- **AI-B43554** [data नहीं] Hidden Leverage & Contingent Liability Trap Filter  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_24_2014_19.txt
- **AI-206D81** [data नहीं] Private Entrepreneur Market Cap Ownership Filter: Long-term portfolio selection me MNCs aur PSUs ko filter out karke sirf Indian Private Entrepreneur-promoted companies me buy position banao.  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_24_2014_19.txt
- **AI-9AFC78** [जाँचा] Combined All-Round Wealth Creator Scoring Model: Fastest, Biggest aur Consistent ranks ke minimum combined sum par stock portfolio select karo.  
  नतीजा: same as AI-85529D  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-E6A2C3** [data नहीं] Common-Size Operating Efficiency Screen (Employee Cost Ratio Structural Reduction): Select companies showing a continuous multi-year drop in Employee Cost as % of Net Sales, resulting in EBITDA margin expansion > 5 perce  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-7B1132** [data नहीं] Intrinsic P/E Formula Rule: Stock Intrinsic P/E = Dividend Payout Ratio / (k - g), buy when Market P/E < Intrinsic P/E  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-F869F2** [data नहीं] Deep Value P/B < 1.0x 5-Year Outperformance Filter  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-17BE85** [data नहीं] Stock-to-Market Relative P/E Valuation Filter: Buy Stock P/E / Market P/E < 1.0x, Avoid/Exit if > 2.0x  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-A64D15** [data नहीं] Mega Overseas Acquisition Avoidance / Exit Rule: Avoid/Exit stocks undertaking large foreign acquisitions  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-ADF293** [data नहीं] Large Unpopular Deregulation Turnaround Setup: Revenue > Rs 2 Trillion + Market Cap < Rs 100 Billion (P/S < 0.05x) + Policy Deregulation Catalyst  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-E13264** [data नहीं] B2C Revenue Resiliency Filter: Prefer B2C Business Models over B2B/B2G to Avoid Cyclical Wealth Destruction  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-AF91C6** [data नहीं] DCF / Valuation Formula: Calculate Intrinsic Share Value = C * (RoC - G) / (R - G), where C = Capital Employed, RoC = Return on Capital Employed, G = Growth in Capital Employed, R = Cost of Capital  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-617ECF** [data नहीं] Bits / Loss-Making Digital Stocks ke liye 3-Method Valuation Averaging Framework: Final Fair Value = Average of (1. DCF Valuation, 2. Peer PSG-based Fair Value, 3. Latest PE Funding Round Valuation)  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-8BD5E7** [data नहीं] Price/Sales to Growth (PSG) Valuation Screen: Target P/S Multiple = Target PSG * Projected Sales CAGR % (Peer PSG par 50% safety haircut lagakar). Target Fair Value = Sales * Target P/S  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-C8BDF1** [data नहीं] FinTech / Discount Broker Scalability Filter: Buy digital broker/fintech stocks with LTV/CAC >= 10x (Lifetime Value to Customer Acquisition Cost) AND EBITDA Margin consistently >= 44%  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-6D0C62** [जाँचा] All-round Wealth Creator Triad Ranking Strategy: Stocks ko (1) Absolute Wealth Created Rank, (2) Price CAGR Rank, aur (3) Annual Outperformance Consistency Rank ke sum of ranks par screen karke top decile ko portfolio me  
  नतीजा: same as AI-85529D  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-4A9BFD** [data नहीं] 15-Year / 10-Year PAT Growth Consistent Stock Screening Rule: Select stocks where over 15 years annual PAT drops >10% max 3 times (or max 2 times in 10 years), no single year PAT drop > 50%, and terminal PAT >= initial P  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-5E83D1** [data नहीं] 3-Year Rolling Consistency Patch Outperformance Setup: Buy any stock (Consistent or Volatile) that enters a 3-year period of steady earnings growth without any PAT drop >10%.  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-4482EE** [जाँचा] All-Round Wealth Creator Composite Rank Score Model  
  नतीजा: same as AI-85529D  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-56F7A8** [data नहीं] Positive Economic Profit (EP) Screen: Select top 500 market-cap stocks where Economic Profit EP = Net Worth * (RoE - 10%) > 0 to generate +8% annual alpha over Nifty 500.  
  नतीजा: needs 5-10y annual PAT/Net worth/RoE history (EP, PEP-G, PEG) — free source नहीं (MO-19/MO-20 family); 2026-11-25  
  स्रोत: motilal_wcs_28_2018_23.txt
- **AI-16157E** [data नहीं] TEMP Hockey-Stick Returns Setup: Buy small/mid-cap stocks (Market Cap rank 201-500) in EP Quintile 2 or 3 with trailing P/E <= 20x and PEP-G < 2.0x for 10-year multi-bagger compounding (>= 25% CAGR).  
  नतीजा: needs 5-10y annual PAT/Net worth/RoE history (EP, PEP-G, PEG) — free source नहीं (MO-19/MO-20 family); 2026-11-25  
  स्रोत: motilal_wcs_28_2018_23.txt
- **AI-DE6B57** [data नहीं] PEP-G (Price-to-EP to EP Growth) Valuation Screen: Buy stocks with PEP-G ratio (PEP / 5-to-10 Year EP CAGR) <= 2.0x to maximize probability of Hockey-Stick valuation expansion.  
  नतीजा: needs 5-10y annual PAT/Net worth/RoE history (EP, PEP-G, PEG) — free source नहीं (MO-19/MO-20 family); 2026-11-25  
  स्रोत: motilal_wcs_28_2018_23.txt
- **AI-74791D** [data नहीं] Quadrant-4 Dual Hockey-Stick Driver Strategy: Target stocks with projected 10-year EP CAGR >= 15% combined with low starting P/E (<= 20x) to trigger 2x P/E expansion for 38% price CAGR.  
  नतीजा: needs 5-10y annual PAT/Net worth/RoE history (EP, PEP-G, PEG) — free source नहीं (MO-19/MO-20 family); 2026-11-25  
  स्रोत: motilal_wcs_28_2018_23.txt
- **AI-12FF95** [जाँच बाकी] Bruised Blue Chips Turnaround Value Investing Strategy: Kharido un Top Blue Chips ko jinka share price 5-saal ke high se >= 50% gir chuka ho aur P/B ratio <= 2.0x par ho.  
  स्रोत: motilal_wcs_29_2019_24.txt
- **AI-CA0C94** [जाँच बाकी] Subsidiary Restructuring & Capital Allocation 18% RoE Benchmark Filter: Un Conglomerates/Blue Chips ko prefer karo jo 3-5 saal me 18% RoE benchmark par sub-units ko evaluate karke non-performing assets divest karte hain.  
  स्रोत: motilal_wcs_29_2019_24.txt
- **AI-642646** [जाँच बाकी] Loss-to-Profit (L-to-P) Turnaround Screening Setup: Un loss-making ya negative net worth wali companies me long-term position lo jo balance sheet restructuring, debt repayment, aur capacity ramp-up ke zariye Loss-to-Prof  
  स्रोत: motilal_wcs_29_2019_24.txt
- **AI-CE1C2C** [जाँच बाकी] Financials Sector Stressed Asset Quality Avoidance / Short Rule: Financials (Banks/NBFCs) me high credit cost, high NPA, aur asset quality deterioration wale stocks ko portfolio se bilkul avoid karo ya short focus list m  
  स्रोत: motilal_wcs_29_2019_24.txt
- **AI-135289** [जाँच बाकी] 17-Year NTD Era Compounder 3-Filter Screening Model: Select stocks from Top 500 market cap with 17-year Sales CAGR >= 12%, 17-year Price CAGR >= 15%, and benchmark outperformance in BOTH sub-periods (2008-2015 & 2015-202  
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-EF7FB9** [जाँच बाकी] MTD Era 5-Factor High-Probability Compounder Filter: Long stocks matching Sector Sales CAGR > 12%, Base Market Leadership Top-3, Base RoE >= 15%, B2C Model, and Base P/E <= Nifty P/E  
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-977994** [जाँच बाकी] PFCE Consumer Durables Sector Allocation Rule: Overweight Consumer Durables (Target 20% Sales CAGR) and Underweight/Avoid FMCG Necessities (Capped ~8% Sales CAGR)  
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-3D51B2** [जाँच बाकी] DCF Longevity Growth Extension Valuation Model: 20% PAT CAGR aur 25% RoE wali compounder companies me agar earnings longevity runway 15 saal ho to max payable P/E 30x tak allow karo (vs 5-year base case P/E 18x).  
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-6B3569** [जाँच बाकी] Frothy P/E Pure Valuation-Driven Multiplier Exit Rule: Fast wealth creator stocks ko exit karo jab price rally bina commensurate profit CAGR ke sirf extreme P/E multiple expansion (P/E > 100x ya trailing P/E growth rate   
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-C2C232** [जाँच बाकी] Other Income & Exceptional Item Profit Adjustment Filter: Reject or apply caution to stock turnaround stories if reported net profit growth is driven by lower base-year exceptional items or if Other Income contributes >   
  स्रोत: https://www.youtube.com/watch?v=STOhl8fjGcY
- **AI-13014A** [जाँच बाकी] Stock Selection via 6-Factor Earnings Acceleration & Quality Screen: Market Cap > Rs 3,000 Cr AND YoY Qtr Sales Growth > Avg Sales Growth AND YoY Qtr Profit Growth > Avg Profit Growth AND YoY Qtr Profit Growth > YoY Qtr   
  स्रोत: https://www.youtube.com/watch?v=r3Jg4OPMcHA
- **AI-C4CA5E** [जाँच बाकी] Integrated Commodity Producer Deep Value Screen: Buy metals/mining stocks with Forward P/E < 8.0x, EV/EBITDA < 6.0x, RoE > 15%, RoCE > 15%, Net Debt Free balance sheet, and captive raw material/power integration > 75%.  
  स्रोत: https://www.youtube.com/watch?v=hvETfAdp3BE
- **AI-BDC6E3** [जाँच बाकी] Go long on Data Center infrastructure & equipment suppliers when AI data center payback period is <= 3 years and annual sector capex growth is projected > 50% YoY.  
  स्रोत: https://www.youtube.com/watch?v=WxAzO7HMiCo
- **AI-DDEE1A** [जाँच बाकी] Restaurant Sector Fundamental Risk Screen: Un restaurant/dining stocks me long position avoid ya cautious rahein jinka revenue model lunch/dinner tak simit ho (low daypart utilization), rental expenses to revenue ratio h  
  स्रोत: https://www.youtube.com/watch?v=HN8ni8UGljc
- **AI-EC0901** [जाँच बाकी] Avoid buying or exit high-valuation retail stocks (P/E > 85x) when top-line growth decelerates sharply (Sales CAGR dropping from >80% to <20%) and Like-for-Like (LFL) store sales growth drops to mid-single digits (~5%).  
  स्रोत: https://www.youtube.com/watch?v=5wNmprpBt3A
- **AI-DC593C** [जाँच बाकी] Retail Sector Tier 2/3 Expansion Drag Filter: Apply a valuation discount / caution tag when >85% of new store additions are concentrated in Tier-2/3 small towns and LFL sales growth is <= 5%.  
  स्रोत: https://www.youtube.com/watch?v=5wNmprpBt3A
- **AI-74BCB0** [जाँच बाकी] Contrarian Turnaround Averaging Setup with Hard Fundamental Thesis Stop-Loss  
  स्रोत: https://www.youtube.com/watch?v=GVg52KoFgNc
- **AI-8FEE95** [जाँच बाकी] Manufacturing & EV Warranty-to-Revenue Defect Ratio Filter  
  स्रोत: https://www.youtube.com/watch?v=GVg52KoFgNc
- **AI-B98ED6** [जाँच बाकी] Legal Expense vs Lease Infrastructure Rent Red-Flag Avoidance Rule  
  स्रोत: https://www.youtube.com/watch?v=GVg52KoFgNc
- **AI-A70DB8** [जाँच बाकी] Dual Institutional Accumulation Filter: Screen for stocks where quarterly FII holding change > 1% AND DII holding change > 1% AND Market Cap > Rs 3,000 Crore, and buy after confirming company growth, debt, cash flow, and  
  स्रोत: https://www.youtube.com/watch?v=H_iOwcpraG4
- **AI-A7E06C** [जाँच बाकी] Hospitality Asset-Light Growth Screen: Buy hotel companies with YoY RevPAR growth outperforming sector peers by > 5 percentage points, occupancy > 80%, and where >= 90% of future room pipeline expansion is via Asset-Ligh  
  स्रोत: https://www.youtube.com/watch?v=4C6kwRkqZso
- **AI-C42BAD** [जाँच बाकी] Auto Component Commodity Price Pass-Through Adjustment Screen: When screening manufacturing/auto component companies reporting headline revenue growth > 30%, subtract raw material price pass-through adjustments (e.g., al  
  स्रोत: https://www.youtube.com/watch?v=4C6kwRkqZso
- **AI-DD02C6** [जाँच बाकी] Jab 30-year US Mortgage Rate > 7.0% ke upar rahe aur US Monthly Housing Starts multi-year average (1.8M) se 20%+ neeche (<= 1.35M) sustain karein, tab Housing, Real Estate aur Cyclical Equities me long positions avoid ka  
  स्रोत: https://www.youtube.com/watch?v=FwhZZreuov4
- **AI-974EB2** [जाँच बाकी] AI / Tech Megacap Reverse Engineering Break-even Valuation Rule: To justify a $2 Trillion market valuation at a 30% after-tax operating margin and 10% cost of capital, a hyper-growth tech company must reach $1.2 Trillion  
  स्रोत: https://www.youtube.com/watch?v=AAi9QIl6gw8
- **AI-467C71** [जाँच बाकी] Enterprise Software Usage-Based Revenue Model Screen: Select enterprise AI and SaaS companies that generate >= 80% of revenue from usage-based pricing models rather than uncapped flat subscriptions.  
  स्रोत: https://www.youtube.com/watch?v=AAi9QIl6gw8
- **AI-4ACE1F** [जाँच बाकी] Non-financial companies mein Debt to Equity ratio < 1.0 hone par hi long-term equity investment position lein; banks aur financial companies ke liye high D/E ratio acceptable hai.  
  स्रोत: https://www.youtube.com/watch?v=-5KGYatkuj8
- **AI-4C575A** [जाँच बाकी] P/E Ratio (Share Price / EPS) ko hamesha same sector ke peer companies ke saath compare karein; cross-sector valuation comparison (jaise Bank vs Pharma) na karein aur lower peer-relative P/E ko prefer karein.  
  स्रोत: https://www.youtube.com/watch?v=-5KGYatkuj8
- **AI-347DDD** [queue में नहीं] Market Cap > 1000 crore  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-697968** [queue में नहीं] ROCE > 20%  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-021E82** [queue में नहीं] ROE > 20%  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-C15AE6** [queue में नहीं] 5‑year average sales growth > 10% per annum  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-7BEC1A** [queue में नहीं] 5‑year average profit growth > 10% per annum  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-190A84** [queue में नहीं] Debt‑to‑Equity ratio < 0.5  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-3E1844** [queue में नहीं] 3‑year average sales growth > 10% per annum  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-B5EC5A** [queue में नहीं] 3‑year average profit growth > 10% per annum  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-C57F2B** [queue में नहीं] Interest Coverage Ratio > 5  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-11ADF7** [queue में नहीं] Promoter Holding > 30%  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-469545** [queue में नहीं] Current Ratio > 1  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-5414B7** [queue में नहीं] 5‑year average operating profit margin > 20%  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-CD5273** [queue में नहीं] FII Holding > 2%  
  स्रोत: https://www.youtube.com/watch?v=0ZHjBrzik_4
- **AI-34CC8B** [जाँच बाकी] Sub-Sector Market Cap & Dual-Metric Ranking Screen: Filter out stocks with Market Cap < Rs 300 Crore (or < Rs 400 Crore), then rank remaining stocks in an upcycling sub-sector on 3-Year Sales Growth and 3-Year ROCE (or P  
  स्रोत: https://www.youtube.com/watch?v=-kipd9eIIPk
- **AI-4FD911** [जाँच बाकी] 18-Month (6-Quarter) Cyclical Gestation Holding Rule: Hold value/cyclical turnaround stock entries for a minimum of 18 months (6 quarters) without rebalancing to allow triggers to reflect in financials.  
  स्रोत: https://www.youtube.com/watch?v=-kipd9eIIPk
- **AI-7E2AF6** [queue में नहीं] FMCG Commodity-Driven Margin Cyclicality Rule: Treat FMCG not as a secular defensive sector, but as a cyclical sector sensitive to crude oil, chemical, sugar, tea, and coffee price cycles and government trade policies.  
  स्रोत: https://www.youtube.com/watch?v=-kipd9eIIPk
- **AI-D90AA7** [जाँच बाकी] Tier-Based FIRE Target Corpus & 50% Return Withdrawal Rule: Set Financial Independence Retire Early (FIRE) target corpus based on city tier (Tier 1: Rs 5 Cr, Tier 2: Rs 3 Cr, Village: Rs 1-1.25 Cr) assuming a 10% CAGR po  
  स्रोत: https://www.youtube.com/watch?v=-kipd9eIIPk
- **AI-97D218** [जाँच बाकी] 6-Factor Fundamental Checklist Screen: Buy stocks where Market Price < Intrinsic Value, P/E > 0 and P/E < 20 (and Stock P/E < Industry P/E), P/B < 2.0, Debt-to-Equity < 2.0 (ideally < 1.0), Institutional + Promoter holdi  
  स्रोत: https://www.youtube.com/watch?v=0kMn-PYCn-w
- **AI-751182** [queue में नहीं] Structural Energy Transition & Demand Tailwind Filter: Un legacy fossil fuel businesses (jaise coal extraction / Coal India) ko long-term portfolio se exclude karo jinki structural future demand khatam ho rahi hai; unke   
  स्रोत: https://www.youtube.com/watch?v=0kMn-PYCn-w
- **AI-4D765C** [जाँच बाकी] गवर्नेंस एवं ऑपरेटर रेड-फ्लैग अवॉइडेंस स्क्रीन: जिन स्टॉक्स में बार-बार ऑडिटर बदल रहे हों, प्रमोटर हिस्सेदारी घट रही हो, या बिना फंडामेंटल ग्रोथ के अचानक तेज प्राइस स्पाइक आए, उन्हें तुरंत बेचें/अवॉइड करें।  
  स्रोत: https://www.youtube.com/watch?v=2W3IV-M_yE4
- **AI-7E729A** [जाँच बाकी] Promoter Wealth Alignment Filter: Evaluate promoter holding based on absolute financial wealth value across all promoter group companies rather than simple percentage holding; avoid small entities where promoter's absolu  
  स्रोत: https://www.youtube.com/watch?v=2bDua8Lmc48
- **AI-0E395E** [जाँच बाकी] Structural Market Share Shift Sector Allocation Strategy: Un sectors/companies me invest karein jo public se private shift ka labh utha kar 10-20 saal me market share double kar sakti hain  
  स्रोत: https://www.youtube.com/watch?v=2nKIz4UxpTQ
- **AI-4913A6** [queue में नहीं] Fast-changing industries me rapidly build hue moats volatile hote hain; un businesses ko long-term hold karne se bachein jahan tech ya industry flux tezi se moat displace kar sakta hai.  
  स्रोत: https://www.youtube.com/watch?v=-vq4NOCrskE
- **AI-ED747B** [queue में नहीं] Un market leader businesses ko portfolio me prefer karein jin ke products decades-long stable consumer habits (jaise confectionery, beverages, gum) par aadharit ho aur jinhe displace karna agle 10-20 saal tak kathin ho.  
  स्रोत: https://www.youtube.com/watch?v=-vq4NOCrskE
- **AI-25E076** [जाँच बाकी] Benjamin Graham Net-Net (Net Current Asset Value) Deep-Value Liquidation Screen: Kharido un companies ko jinki Market Capitalization unke Net Current Asset Value [Total Current Assets (Cash + 1-Year Expected Cash Flow/Re  
  स्रोत: https://www.youtube.com/watch?v=0afw5cyv3Dc
- **AI-012F1C** [जाँच बाकी] High ROCE Low Capital-Employed Compounder Filter: Long-term compounding ke liye Book Value / P/B multiples ko ignore karein aur un businesses ko select karein jo high Return on Capital Employed (ROCE) deliver karte hain   
  स्रोत: https://www.youtube.com/watch?v=0afw5cyv3Dc
- **AI-85A399** [जाँच बाकी] Graham 5-Year Drawdown Tolerance & Non-Forced Selling Rule: Ek investor ko 5 saal ke rolling horizon me bottom se +50% tezi aur peak se -33% normal drawdown ke liye taiyar rehna chahiye; jab tak price aapke book ke anuko  
  स्रोत: https://www.youtube.com/watch?v=0afw5cyv3Dc
- **AI-CB884D** [queue में नहीं] Business Risk Triad Moat Checklist: Kisi bhi stock me lambi avadhi ke liye paisa lagane se pehle 3 business risk factors check karein: (1) Debt capitalization structure jo creditors ke risk ko badhata ho use avoid karein  
  स्रोत: https://www.youtube.com/watch?v=0afw5cyv3Dc
- **AI-BDAFA1** [जाँच बाकी] 15% Step-Up Monthly SIP Strategy: Rs 1,000/month se shuru karke har saal SIP amount 15% badhayein, 15% CAGR return par 25 saal me Rs 1 Crore target corpus hasil karein.  
  स्रोत: https://www.youtube.com/watch?v=3UF0ymVdYLA
- **AI-064186** [जाँच बाकी] 8-to-10 Stock Diversified Portfolio Horizon Rule: High-growth economy me minimum 8 se 10 growth stocks ka portfolio banakar kam se kam 5 saal ke liye hold karein 18%-20% CAGR return target ke liye.  
  स्रोत: https://www.youtube.com/watch?v=3UF0ymVdYLA
- **AI-FDC11A** [queue में नहीं] Consumer Product Familiarity & Ground Reality Selection Principle: Sirf complex financial ratio/balance sheet par nirbhar rehne ke bajaye un companies ke stocks chuniyen jinhe end-consumers (ya aap khud) daily life me pa  
  स्रोत: https://www.youtube.com/watch?v=3UF0ymVdYLA
- **AI-ACE777** [जाँच बाकी] Financially Fat Margin of Safety Rule: Buy stocks only when there is a massive margin of safety where Market Cap is <= 40% of Estimated Intrinsic Value (e.g. $35B price vs $100B intrinsic value), avoiding over-precise 3-  
  स्रोत: https://www.youtube.com/watch?v=3kuOQxFArvs
- **AI-F615D7** [जाँच बाकी] Runaway Consumer Brand Moat & Price Inelasticity Rule: Invest in runaway category-leader consumer brand stocks with strong customer loyalty and pricing power where buyers won't switch to substitutes for minor price diffe  
  स्रोत: https://www.youtube.com/watch?v=3kuOQxFArvs
- **AI-16C792** [queue में नहीं] Overriding Consideration vs Micro Due Diligence Selection Rule: Reject investment deals whose value or thesis depends on fine-grained micro details (specific lease agreements, labor contracts); select only opportunities   
  स्रोत: https://www.youtube.com/watch?v=3kuOQxFArvs
- **AI-3BF414** [जाँच बाकी] 10-Year Cumulative PAT Summation Valuation Strategy: Agle 10 saalon ke total expected profits (GP Summation formula se) calculate karo; agar Current Market Cap < 10-Year Cumulative Expected PAT ho, to stock Buy karo.  
  स्रोत: https://www.youtube.com/watch?v=48-LeDZCe7E
- **AI-3FF8A4** [queue में नहीं] Terminal Value & Business Predictability Valuation Filter: High longevity consumer businesses (FMCG/B2C) ko high valuation P/E (30x-60x) do, jabki cyclical/project-based Infrastructure & B2G businesses ko low P/E cap (<=  
  स्रोत: https://www.youtube.com/watch?v=48-LeDZCe7E
- **AI-4D3697** [जाँच बाकी] B2C Pricing Power vs 100% B2G Project Risk Avoidance Rule: Prefer B2C (Business-to-Consumer) businesses with high gross margins over 100% B2G (Business-to-Government) companies due to payment delays and policy risks.  
  स्रोत: https://www.youtube.com/watch?v=48-LeDZCe7E
- **AI-609272** [जाँच बाकी] 3-Year Fundamental Compounder Stagnancy Exit Rule: Naye fundamental stock buy position ko 3 saal ka holding window do; agar 3 saal me business expected PAT growth/doubling nahi deta, to loss me bhi full exit karo.  
  स्रोत: https://www.youtube.com/watch?v=48-LeDZCe7E
- **AI-1F267D** [जाँच बाकी] Quarterly Earnings Target Variance Review Rule: Har quarter expected PAT vs actual PAT tracking karo; agar actual PAT target miss kare (> 4-5% variance shortfall), to immediate fundamental cause review karo.  
  स्रोत: https://www.youtube.com/watch?v=48-LeDZCe7E
- **AI-CCD0EC** [जाँच बाकी] Long-term investment portfolio ke liye har sector (Banking, Hydro, Finance, Microfinance) mein pichhle 3 saal ke average total dividend payout (Bonus Share % + Cash Dividend %) ki ranking nikalein aur sirf top 2-3 leader  
  स्रोत: https://www.youtube.com/watch?v=4jXGqWkt-wM
- **AI-E2635F** [जाँच बाकी] Un stocks me position accumulate karein jinka Operating Profit continuously grow ho raha ho aur Net Profit ko heavy Fixed Assets (Plant & Machinery capacity expansion) me reinvest kiya ja raha ho.  
  स्रोत: https://www.youtube.com/watch?v=01cBibuJijo
- **AI-F6101B** [queue में नहीं] Un manufacturing/processing businesses ko prefer karein jo raw material price fluctuations se bachne ke liye suppliers ke saath long-term fixed Futures Contracts me enter karte hain.  
  स्रोत: https://www.youtube.com/watch?v=01cBibuJijo
- **AI-8185BD** [जाँच बाकी] High-profit generating companies me tabhi position lo/hold karo jab company fair valuation par systematically apne outstanding shares repurchase (buyback) kar rahi ho, jisse long-term equity ownership percentage bina nay  
  स्रोत: https://www.youtube.com/watch?v=2jqAaEqhvuM
- **AI-03C958** [जाँच बाकी] Capital allocation strictly un productive assets (farms, rental real estate, operating businesses) me karein jo tangible income/yield generate karte hain; zero intrinsic cash flow wale non-productive assets (jaise Bitcoi  
  स्रोत: https://www.youtube.com/watch?v=2jqAaEqhvuM
- **AI-F64A8D** [queue में नहीं] Un businesses me long-term compounding position lo jinka business model aur competitive advantage (moat) itna saral aur durable ho ki mediocre ya poor management aane par bhi business earnings affect na hon.  
  स्रोत: https://www.youtube.com/watch?v=2jqAaEqhvuM
- **AI-379C79** [queue में नहीं] Market Share Loss Stagnant Revenue Warning Rule: Agar kisi company ka Net Profit badh raha ho lekin Revenue lagataar flat/stagnant rahe jabki peer companies ka revenue badh raha ho, to market share loss ke dar se stock s  
  स्रोत: https://www.youtube.com/watch?v=-EcsEA0GevM
- **AI-FF003C** [जाँच बाकी] Screen and categorize stocks based on Market Cap: Large Cap (> Rs 20,000 Cr) for low risk/low return, Mid Cap (Rs 5,000-20,000 Cr) for moderate risk/growth, Small Cap (Rs 1,000-5,000 Cr) for high risk/high growth, and av  
  स्रोत: https://www.youtube.com/watch?v=-QUfvtpgn18
- **AI-98E713** [जाँच बाकी] Screen and invest in stocks where institutional and promoter ownership (Promoters + FIIs + DIIs) holds a high combined majority stake in the shareholding pattern.  
  स्रोत: https://www.youtube.com/watch?v=-QUfvtpgn18
- **AI-0DAD00** [जाँच बाकी] Exit or avoid stocks immediately if company total liabilities are continuously increasing year-over-year while net profit is continuously declining.  
  स्रोत: https://www.youtube.com/watch?v=-QUfvtpgn18
- **AI-030070** [जाँच बाकी] Equity Portfolio Target CAGR Benchmark: Long-term equity portfolio ke liye realistic target 18% se 21% annual compounding (CAGR) rakhein, jisme capital har 3.5 se 4 saal me double hota hai.  
  स्रोत: https://www.youtube.com/watch?v=-TNZcXjzPyg
- **AI-7A5946** [queue में नहीं] Market Supremacy & Error Acceptance Rule: Market price movement ko hamesha apne conviction se upar rakhein; agar market aapki investment thesis ke khilaf jaye to galti maan kar exit karein.  
  स्रोत: https://www.youtube.com/watch?v=-TNZcXjzPyg
- **AI-3B53D2** [जाँच बाकी] Market Outperformance Growth Screen: Select stocks whose multi-year EPS/price growth CAGR is at least 2x the broad market index CAGR (Nifty/Sensex ~12% -> Stock CAGR >= 24%) across 11+ years of market cycles.  
  स्रोत: https://www.youtube.com/watch?v=-VFjQijIMww
- **AI-8F453F** [जाँच बाकी] High Order Book Value Visibility Screen: Select capital goods, PSU, defense, or auto companies where order book value is significantly large relative to market cap or annual revenue, providing multi-year earnings visibil  
  स्रोत: https://www.youtube.com/watch?v=-VFjQijIMww
- **AI-FED9CF** [queue में नहीं] Strong Managerial Leadership Quality Filter: Evaluate company MD/CEO leadership and operational execution capabilities over passive business metrics before making large allocations.  
  स्रोत: https://www.youtube.com/watch?v=-VFjQijIMww
- **AI-700653** [जाँच बाकी] Promoter Integrity & Fraud Avoidance Screen: Avoid or exit companies displaying accounting irregularities, fake borrower creation, shell company networks, or promoter fraud regardless of cheap valuation.  
  स्रोत: https://www.youtube.com/watch?v=-VFjQijIMww
- **AI-F7BB26** [जाँच बाकी] Small-Cap Growth Headroom Focus Rule: Prefer investing in small-cap companies with Market Cap < Rs 5,000 Crore over large/mid-caps to capture high compounding potential for multibagger returns.  
  स्रोत: https://www.youtube.com/watch?v=0r7sQLfOt_U
- **AI-8C8C83** [जाँच बाकी] Solar Value Chain Integration Screen: In the solar sector, prefer companies that backward-integrate into Solar Cell (and Ingot/Wafer) manufacturing over pure module assemblers, as cell capacity commands higher EBITDA mar  
  स्रोत: https://www.youtube.com/watch?v=0vcpmbL_BLs
- **AI-E59915** [जाँच बाकी] Captive Solar Power Margin Expansion Catalyst Screen: Screen for power-intensive manufacturing/metal/pharma companies commissioning captive solar power plants to capture a projected 7% to 8% QoQ EBITDA margin expansion f  
  स्रोत: https://www.youtube.com/watch?v=0vcpmbL_BLs
- **AI-E68027** [queue में नहीं] Solar Cell Technology Obsolescence Filter: Avoid or exit solar cell manufacturing stocks that lag in upgrading cell technology (e.g., remaining on legacy Mono-PERC instead of transitioning to TOPCon / HJT / IBC / Tandem)  
  स्रोत: https://www.youtube.com/watch?v=0vcpmbL_BLs
- **AI-E79B75** [जाँच बाकी] TAM (Total Addressable Market) Low Penetration Runway Filter: Un sectors ki companies me invest karein jahan domestic per capita consumption global average ke 50% se bhi kam ho (jaise Auto ownership 126 vs global 350 per  
  स्रोत: https://www.youtube.com/watch?v=14Juip7OXFM
- **AI-DE6900** [queue में नहीं] Fragile Multi-Step Chain-of-Events Avoidance Screen: Reject investments in companies whose turnaround or growth model depends on a fragile, unproven chain of external adoption events or slow third-party behavior changes.  
  स्रोत: https://www.youtube.com/watch?v=1l3OEha70og
- **AI-269AF0** [queue में नहीं] Simple Understandable Business vs Complex High-Tech Filter: Avoid investing in complex, trendy high-tech stocks that you do not understand; prioritize simple, familiar B2C businesses quietly expanding their footprint.  
  स्रोत: https://www.youtube.com/watch?v=1l3OEha70og
- **AI-3AEDC2** [queue में नहीं] Bina leverage/karz ke sirf swayam ke kamaye hue surplus funds se hi market me invest ya trade karein taaki loss hone par emotional ya financial damage na ho (number nahi diya)  
  स्रोत: https://www.youtube.com/watch?v=2LCUse19lbk
- **AI-093F52** [जाँच बाकी] Bina actual earnings/profit wale narrative-driven aur hyper-valued stocks/IPOs ('kagaz ke phool') ko buy karne se bachein kyunki lambi avadhi me share price hamesha actual business earnings par hi base hota hai  
  स्रोत: https://www.youtube.com/watch?v=2LCUse19lbk
- **AI-6D512F** [queue में नहीं] Fast-growing companies me position lene se pehle promoter integrity, dedication aur management track record ko sabse pehla filter banayein  
  स्रोत: https://www.youtube.com/watch?v=2LCUse19lbk
- **AI-96AC78** [queue में नहीं] Trading (capital generation) aur Investing (wealth compounding) ke portfolios aur mindsets ko bilkul alag rakho; kabhi bhi failed trade ko investment me convert mat karo.  
  स्रोत: https://www.youtube.com/watch?v=417fzjuOI8A
- **AI-E0E259** [जाँच बाकी] Net Cash Balance Sheet Safety Filter (Ford Rule): Total Cash + Marketable Securities me se Long-Term Debt ghata kar Net Cash nikalein; jab Cash > Long-Term Debt ho to company zero-bankruptcy risk par hoti hai.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-16AE75** [जाँच बाकी] Single Customer Concentration Avoidance Screen: Un suppliers ya manufacturing companies me long position avoid/exit karein jo apni kul revenue ka 25% se 50% hissa kisi ek single customer ko bechte hon.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-F411D1** [जाँच बाकी] Small Portfolio Concentration & Return Requirement Rule: Outperformance ke liye individual portfolio me 3 se 10 carefully chosen stocks rakhein aur net 12-15% CAGR target karein.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-09D5E2** [जाँच बाकी] High-Moat Quality Compounder P/E Discount Screen: Buy market leaders with extreme competitive moats when P/E drops to 12x-13x, even if Price-to-Book (P/B) appears high (~3x).  
  स्रोत: https://www.youtube.com/watch?v=2e9oqd9V8Wk
- **AI-782403** [queue में नहीं] Low Barrier to Entry Industry Filter: Avoid investing in commoditized businesses or sub-sectors where easy entry allows competitors to flood in and erode profitability.  
  स्रोत: https://www.youtube.com/watch?v=2e9oqd9V8Wk
- **AI-725377** [queue में नहीं] Holistic Qualitative-Quantitative Valuation Rule: Avoid using rigid textbook DCF formulas; evaluate intrinsic value by combining qualitative moat strength with margin of safety between value and price.  
  स्रोत: https://www.youtube.com/watch?v=2e9oqd9V8Wk
- **AI-12C98B** [queue में नहीं] Bade capital allocation aur significant portfolio impact ke liye sirf badi market size wale sectors me deep expertise aur stock selection par focus karein.  
  स्रोत: https://www.youtube.com/watch?v=2fEvzJjVWw0
- **AI-7E098F** [queue में नहीं] Un sectors ko stock selection ke liye prioritize karein jahan business outcomes aur stock returns me high dispersion/disparity ho (jaise Tech), bajaye low-dispersion commoditized sectors (jaise Oil/Commodities) ke.  
  स्रोत: https://www.youtube.com/watch?v=2fEvzJjVWw0
- **AI-CFBB38** [queue में नहीं] Invest in businesses you understand and that sell essential products (e.g., water, waste management)  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-44CD57** [जाँच बाकी] Banking Stocks Valuation Benchmark: RoA >2% wale banks ko premium P/B multiples par buy/hold karein; RoA <1% wale banks ko low valuation multiples par screen/tag karein.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-18F519** [जाँच बाकी] RoE Trajectory Expansion Screen: Static high RoE wali companies ke mukabla un stocks ko prefer karein jinka RoE improving trend (10% -> 15% -> 20%+) par ho.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-603578** [queue में नहीं] Unprotected High Margin Sector Competition Threat Filter: High Profit Margin (>30-50%) businesses me agar entry barriers/regulatory moat na ho to new competition ke aane par PE contraction risk rehta hai.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-013224** [जाँच बाकी] High Dividend Yield (>4-7%) Defensive Downside Protection Rule: High dividend yield stocks volatile market mein capital preservation offer karte hain, par unme capital appreciation/growth limited hoti hai.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-A900AF** [जाँच बाकी] Multi-Index Broad Market ETF SIP Allocation Rule: Individual stock picking ki jagah Large Cap, Mid Cap aur Small Cap indices (top 700 companies) ko combine karne wale Index ETFs/Direct Mutual Funds me long-term SIP karei  
  स्रोत: https://www.youtube.com/watch?v=66CibydGEJA
- **AI-802395** [queue में नहीं] Superstar Investor Portfolio Mirroring Avoidance Rule: Famous star investors ke stock picks ko bina unki exact entry price aur valuation thesis jaane replicate mat karein.  
  स्रोत: https://www.youtube.com/watch?v=66CibydGEJA
- **AI-7656A5** [जाँच बाकी] Portfolio Sector Weight Alignment Rule: Active portfolio me main sectors (jaise Banking/Financials) ka weight benchmark index (Nifty) ke weight (~40%) se severely underweight (e.g. 5%) mat rakhein.  
  स्रोत: https://www.youtube.com/watch?v=66CibydGEJA
- **AI-EC9243** [जाँच बाकी] Long-Term Uptrend Chart Filter: Google/Charting platform par stock ka 'Max' (long-term) chart dekhein aur sirf wahi stocks chunen jinka trend left-to-right upar ki taraf ho; downside trajectory wale stocks ko screen out   
  स्रोत: https://www.youtube.com/watch?v=68qyrlDK3dY
- **AI-CC5A13** [जाँच बाकी] Consistent Debt Reduction / Debt-Free Screening Rule: Company ki pichhle 4-5 saal ki balance sheet screen karein aur sirf un companies ko chunen jinka Total Debt saal-dar-saal ghat raha ho ya company debt-free (Total Deb  
  स्रोत: https://www.youtube.com/watch?v=68qyrlDK3dY
- **AI-4ABC77** [queue में नहीं] Company Business Background & Dispute Verification Check: Nivesh karne se pehle Wikipedia aur official website se company ki sthapna history, legal disputes, aur business partnerships qualitative search se verify karein.  
  स्रोत: https://www.youtube.com/watch?v=68qyrlDK3dY
- **AI-6AE1AB** [जाँच बाकी] 30-year index compounding rule: Broad stock market index me 30-year horizon tak invest karne par capital inflation (CPI 2x growth) ke mukable 10x purchasing power ($10,000 to $200,000) generate karta hai.  
  स्रोत: https://www.youtube.com/watch?v=6DFTsscaMf4
- **AI-5C6A47** [queue में नहीं] Bottoms-Up Business Selection over Top-Down Macro Market Timing: Macro predictions (market crash, economic boom, recessions) ko ignore karke individual business intrinsic value par focus karein.  
  स्रोत: https://www.youtube.com/watch?v=6DFTsscaMf4
- **AI-1EEC90** [जाँच बाकी] Low-Cost Index Fund Allocation Strategy: Actively managed funds (0.5%-1.5% expense ratio) ke bajaye low-cost index funds (0.02% expense ratio) ko prefer karein kyunki >90% active funds 10-20 saal me index ko underperform  
  स्रोत: https://www.youtube.com/watch?v=6DFTsscaMf4
- **AI-F95E46** [जाँच बाकी] Zero-Cost Float Capital Business Model Screen: Insurance sector me un companies ko prioritize karein jo strict underwriting discipline ke saath massive interest-free float capital generate kar sakein.  
  स्रोत: https://www.youtube.com/watch?v=6DFTsscaMf4
- **AI-693114** [जाँच बाकी] ScanX Quality Compounder 11-Filter Screener: Select stocks with Market Cap > Rs 5,000 Cr, Last Year ROE >= 20%, Last Year ROCE >= 20%, ROA >= 10%, 10-Year Average ROE >= 15%, Debt/Equity <= 0.5, 10-Year OPM >= 15%, 5-Yea  
  स्रोत: https://www.youtube.com/watch?v=6s6lGzjIWm8
- **AI-64B0B9** [जाँच बाकी] SLBM Long-Term Portfolio Yield Enhancement Strategy: Rent out quality compounder stocks held in demat via Stock Lending and Borrowing Mechanism (SLBM) to generate an additional 4% to 6% per annum return.  
  स्रोत: https://www.youtube.com/watch?v=6s6lGzjIWm8
- **AI-B5E85A** [जाँच बाकी] Per-Unit Realization Step-Up Filter: Un precision engineering companies ko accumulation zone me dekhein jinka per-kg realization line (e.g. Rs 245/kg se Rs 345/kg) 40%+ se improve ho raha ho.  
  स्रोत: https://www.youtube.com/watch?v=75BahQQS60g
- **AI-0DD284** [जाँचा] Daily timeframe par kisi bhi stock mein naye investment ki entry tabhi lein jab stock ka price 50 Daily EMA ke UPAR trade kar raha ho; agar price 50 Daily EMA ke NEECHE hai toh buy karne se strictly bachein.  
  नतीजा: r122: 50EMA ke upar hi kharido = uptrend filter (B placebo + 0.9 baseline); filter theek, edge nahi  
  स्रोत: https://www.youtube.com/watch?v=7ASY4PtZUTQ
- **AI-E18048** [queue में नहीं] Parent Guarantee Asset Allocation Expansion Rule: Independent insurance companies me regulatory/solvency ratios ke karan equity allocation limited rehta hai, lekin agar company ke paas strong parent balance sheet guarant  
  स्रोत: https://www.youtube.com/watch?v=7LkIx1OZ9v8
- **AI-BADC09** [जाँच बाकी] Retained Earnings Test: Company tabhi dividend rok kar reinvest kare jab har ₹1 retained capital par ₹1 se zyaada ki long-term market/intrinsic value produce kar sake.  
  स्रोत: https://www.youtube.com/watch?v=7Z6x-Ov1smU
- **AI-761E99** [queue में नहीं] No-Flavor-Fatigue / Repeat Consumption Frequency Moat: Food, beverage ya consumer goods me un products ko prioritize karein jinka sensory saturation (flavor memory) zero ho, jisse daily 5-8 times repeat consumption possi  
  स्रोत: https://www.youtube.com/watch?v=7Z6x-Ov1smU
- **AI-756B06** [queue में नहीं] DFC / Rail Infrastructure Modal Shift Filter: Logistics universe me un rail-container ya multi-modal freight operators (jaise CONCOR) ko long-term portfolio me chuno jo Dedicated Freight Corridors (DFC) se jude hon aur r  
  स्रोत: https://www.youtube.com/watch?v=7t48Ymrthek
- **AI-19035F** [queue में नहीं] Energy Security Strategic Terminal Moat Rule: Un energy logistics operators (jaise Aegis Logistics) ko port terminal space me chuno jinke paas essential imported commodities (jaise LPG jahan India 60% import par dependen  
  स्रोत: https://www.youtube.com/watch?v=7t48Ymrthek
- **AI-576C2E** [जाँच बाकी] Asset-Light Digital Aggregator Multi-Service Monetization Screen: Asset-light logistics platforms (jaise BlackBuck) me tab invest karein jab unka core merchant/trucker ecosystem reach significant ho (e.g. >25% market eco  
  स्रोत: https://www.youtube.com/watch?v=7t48Ymrthek
- **AI-CA94D2** [queue में नहीं] Expect long‑term equity portfolio returns of 15‑24 % per annum (average 18‑21 %) and use this as a benchmark for evaluating any sector or stock thesis.  
  स्रोत: https://www.youtube.com/watch?v=7sZwr9waTGY
- **AI-058A3C** [जाँच बाकी] Buy only when market price is at least 25% below intrinsic value (margin of safety)  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-C8D7A7** [queue में नहीं] Prefer companies with ROE >= 20% and debt-to-equity < 0.5  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-19F84A** [queue में नहीं] Invest only in businesses that are simple and understandable (within circle of competence)  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-326E93** [जाँच बाकी] Prefer companies with a consistent operating history (>=5 years stable revenue)  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-914536** [queue में नहीं] Prefer franchise businesses (high barriers, no close substitutes) over commodity businesses  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-D4B394** [जाँच बाकी] Rational management should return excess cash to shareholders (dividends/buybacks) or invest in projects with ROIC > cost of capital  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-4684D8** [queue में नहीं] Focus on Return on Equity (ROE) rather than Earnings Per Share (EPS) as performance metric  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-AED339** [जाँच बाकी] Calculate Owner Earnings = Net Income + Depreciation + Amortization – CapEx and use as cash flow metric  
  स्रोत: https://www.youtube.com/watch?v=-s7OKNYZSoE
- **AI-9B587E** [जाँचा / बेकार] Young Company Growth Multiplier: Incorporation/Listing umar < 10 saal wali companies ko pick karo  
  नतीजा: MO-17 बेकार: listed 1-3y next 12m -2.6% vs mkt (r055)  
  स्रोत: motilal_wcs_12_2002_07.txt
- **AI-9197A2** [जाँचा / बेकार] Market Outperformance Wealth Creation Filter: 5-Year Stock Price CAGR > 5-Year Benchmark (Sensex) Price CAGR  
  नतीजा: r058: 5y CAGR > median -> next 12m -4.5% vs rest (39% starts +), har daur negative. बेकार  
  स्रोत: motilal_wcs_18_2008_13.txt
- **AI-184C53** [जाँचा / बेकार] Structural Wealth Destroying Sector Avoidance Filter: Completely avoid long positions in Utilities, Capital Goods, Real Estate, Metals/Mining, and Telecom sectors during economic/policy slowdowns.  
  नतीजा: r057: बेकार (MO-22)  
  स्रोत: motilal_wcs_19_2009_14.txt
- **AI-8429FA** [जाँचा / बेकार] 3-Year Rolling Outperformance Consistency Screen (Consistent Wealth Creator Filter): Minimum 65% (>=15 out of 23) rolling 3-year periods me Sensex ko outperform karne wale stocks pick karo.  
  नतीजा: consistency family (MO-26/AI-9197A2) बेकार; rolling-3y variant skip  
  स्रोत: motilal_wcs_25_2015_20.txt
- **AI-0124AD** [जाँचा / बेकार] 5-Year Outperformance Consistency Screen: Un stocks ko select karo jo 5-year period mekam se kam 4 saal benchmark index (Sensex) ke annual return ko outperform karein.  
  नतीजा: MO-26 k=4 test me: next yr -0.6% → बेकार  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-CCEDA6** [जाँचा / बेकार] Allocate to Nifty Consumer Durables Index to capture structural consumer spending outperformance over Nifty 50 by ~4% CAGR over a 2-year holding period.  
  नतीजा: r153: durables index साल-वार ±20pp, 2y rolling 60% आगे → बेकार  
  स्रोत: https://www.youtube.com/watch?v=soethk5JVBY
- **AI-D5BC93** [जाँचा / बेकार] Daily chart par jab 50 EMA (fast) 200 EMA (slow) ko neeche se upar cross kare (Golden Crossover), toh long-term positional buying signal banta hai.  
  नतीजा: r122 बेकार  
  स्रोत: https://www.youtube.com/watch?v=7ASY4PtZUTQ
