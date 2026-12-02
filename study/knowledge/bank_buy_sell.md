# Knowledge Bank: buy_sell

135 नियम (duplicate हटाकर). status = test_queue; verdict = हमारे test का नतीजा. Numbers सिर्फ़ code से (study/research/rNNN).

- **AI-07BCC4** [जाँचा / analysis] BSE MidCap / SmallCap Monthly Return Persistence (Lag-1 Momentum): Monthly candle close par agar pichle mahine ka return positive raha ho toh index me long position hold karo  
  नतीजा: Tested r056: EW mid/small proxy after up-month +3.4%/m vs +0.9 after down (2003-26); strat CAGR below B&H (cash 0%) but max DD -42 vs -67; last 12m failed (autocorr -0.3); Nifty it  
  स्रोत: arx_1510_03704v1_is_the_indian_stock_market_efficient_a_compre.txt
- **AI-7FFE0C** [जाँचा / analysis] Nifty aur Sensex ke daily closing data par AR(2) Autoregressive equation (Index_t = Constant + 1.077 * Index_{t-1} - 0.077 * Index_{t-2}) ka upyog karke agle din ki directional position lena  
  नतीजा: = ARX-01 (AR(2) 1.077/-0.077 ≈ lag-1 return 0.077): up-day ke baad 55.7% vs 49.8%, last 6m weak (r055) → analysis  
  स्रोत: arx_2012_01160v1_a_study_on_the_efficiency_of_the_indian_stock.txt
- **AI-5BFF5D** [जाँचा / analysis] Multi-Year Consolidation All-Time High Breakout Strategy (Monthly Timeframe)  
  नतीजा: r123: analysis (base>60m 250d excess +16.6, 2R hit 54%, survivorship/recent weak)  
  स्रोत: https://www.youtube.com/watch?v=KE1YPxoCiwg
- **AI-B14C35** [जाँचा / analysis] Swing Position Stagnancy Time Exit Rule: Trim or exit a swing trading position completely if the stock fails to expand upward after 7 to 8 trading days, even if the stop-loss is not hit.  
  नतीजा: r087: 186k swing trades (20d breakout / dip in uptrend, SL7 TG15 30d). Day-8 exit if no +3%: stagnant trades kept -1.2 vs exit -2.3 (2013-20) -> exit worse per trade; per-day sligh  
  स्रोत: https://www.youtube.com/watch?v=9DRRaq00dfU
- **AI-8E658C** [जाँचा / analysis] Impulse Pullback Swing Strategy: Market Cap > 500 Cr stocks me jab 1-4 daily candles me 10%+ ki tezi bane aur sabhi candles clean (green) hon, tab pehli candle ke low se 3% upar Buy Limit lagayein, SL pehli candle ke low  
  नतीजा: duplicate IP-01 r106 (analysis)  
  स्रोत: https://www.youtube.com/watch?v=2AG5N6NhSEw
- **AI-44FE2E** [जाँचा] Buy ICICI Bank on multi-year/52-week breakout with 20-week avg volume doubling, daily/weekly/monthly RSI strong, and positive RS vs Nifty 500  
  नतीजा: 52w breakout tested 22 Nov chat: +0.52R vs random +0.34R, 47% hit; volume 2x/3x adds nothing  
  स्रोत: https://www.youtube.com/watch?v=G_E1uOB_I8w
- **AI-593A4D** [जाँचा] Deep Q-Network (DQN) Reinforcement Learning Portfolio Allocation Strategy: Rolling window correlation matrix ko state, weight adjustment (Buy/Sell/Hold) ko action, aur Sharpe Ratio ko reward maankar Deep Q-Learning model  
  नतीजा: portfolio weighting technique, entry signal nahi; skip (generic)  
  स्रोत: arx_2305_17523v1_a_comparative_analysis_of_portfolio_optimizat.txt
- **AI-218928** [जाँचा] Hierarchical Risk Parity (HRP) Portfolio Asset Allocation: Correlation distance matrix, quasi-diagonalization aur recursive bisection inverse-variance allocation dwara stock portfolio weights assign karein.  
  नतीजा: portfolio weighting technique; skip (generic)  
  स्रोत: arx_2305_17523v1_a_comparative_analysis_of_portfolio_optimizat.txt
- **AI-3FADD5** [जाँचा] Markowitz Maximum Sharpe Ratio Optimization Setup: Annualized daily log returns aur annualized covariance matrix (daily std * sqrt(252)) dwara quadratic programming solve karke highest Sharpe ratio portfolio weight w con  
  नतीजा: Markowitz max-Sharpe — generic, overfit; skip  
  स्रोत: arx_2305_17523v1_a_comparative_analysis_of_portfolio_optimizat.txt
- **AI-B606C3** [जाँचा] Polyspectral K-Means (k=5) Portfolio Diversification Filter  
  नतीजा: clustering diversification — generic; skip  
  स्रोत: arx_2504_07021v1_polyspectral_mean_based_time_series_clusterin.txt
- **AI-CEB511** [data नहीं] 8-Year Sector-Relative RoE Persistence Screen (Economic Moat Filter)  
  नतीजा: fundamentals/macro history (5-10y RoE, PAT, GDP, sector size) nahi — WCS/Motilal style; data source milne par  
  स्रोत: motilal_wcs_17_2007_12.txt
- **AI-C7FA4C** [जाँचा] Focused Portfolio 15-20 Stock Optimal Risk-Diversification Rule: Maximum portfolio performance aur downside protection ke liye portfolio me exactly 15 se 20 non-correlated sector stocks rakho  
  नतीजा: 15-20 stock diversification — generic; skip  
  स्रोत: motilal_wcs_21_2011_16.txt
- **AI-E3BF23** [data नहीं] Forensic Quality Screen: OCF to PAT Conversion Ratio Filter  
  नतीजा: 24 Nov: 5-20 saal fundamentals/P/E/RoE/shareholding itihaas chahiye (nahi hai)  
  स्रोत: motilal_wcs_24_2014_19.txt
- **AI-E5B50B** [data नहीं] Consistents P/E Below 10-Year Median Entry Strategy: Buy 'Consistent' stocks when current trailing P/E ratio is lower than its 10-year median P/E ratio.  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-5445CD** [data नहीं] Volatile Large-Cap P/B Below 10-Year Median Mean-Reversion Strategy: For top 200 market-cap volatile stocks, buy when current P/B is below 10-year median P/B and exit when P/B expands significantly above median.  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-B2F667** [data नहीं] Lesser-Known Consistents Screening Rule: Buy stocks with listed history < 10 years but financial history >= 10 years, having 10-year Average RoE >= 15%, 10-year PAT CAGR >= 15%, and Current P/E < 10-Year Median P/E.  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-B9170F** [data नहीं] 5-Year Outperformance Persistence (Consistency Score) Screen  
  नतीजा: fundamentals/mcap/sector इतिहास नहीं (24 Nov 18:11)  
  स्रोत: motilal_wcs_27_2017_22.txt
- **AI-03D047** [जाँच बाकी] Capital Market Ecosystem High-RoE Outperformance Trigger: Go long Capital Market Intermediaries when Demat Account YoY Growth > 20% AND Mutual Fund Equity AUM CAGR > 18%  
  स्रोत: motilal_wcs_30_2020_25.txt
- **AI-F6B22A** [जाँच बाकी] FMCG Sector Mean-Reversion Valuation & Institutional Flow Trigger: Accumulate Nifty FMCG / sector leaders when sector forward P/E trades significantly below its 5-year average (e.g., 35.4x vs 43.2x 5-yr avg) combined wit  
  स्रोत: https://www.youtube.com/watch?v=MpE4ymHOy-0
- **AI-8B6F73** [जाँच बाकी] Staggered Tranche Buying on Quality Tech/AI Market Leaders During Severe News-Driven Pullbacks  
  स्रोत: https://www.youtube.com/watch?v=TV-ZFZRKR-g
- **AI-EB7ADA** [जाँच बाकी] Go long on Nifty 50 index on retracements to the 25,300 - 25,600 range during a 25,600 - 26,000 consolidation phase, targeting a directional breakout above 26,000.  
  स्रोत: https://www.youtube.com/watch?v=soethk5JVBY
- **AI-E03B5E** [जाँच बाकी] BSE Ltd Swing Buy: Buy at Rs 3,990.40 with high volume price action, Stop Loss at Rs 3,689, Target at Rs 4,435 (previous ATH).  
  नतीजा: single-stock tip: forward watch only (tips_tracker)  
  स्रोत: https://www.youtube.com/watch?v=soethk5JVBY
- **AI-569090** [जाँच बाकी] Wockhardt Pharma Swing Buy: Buy at Rs 2,233.70, Stop Loss at Rs 2,043, Target at Rs 2,763 on pharma sector momentum.  
  नतीजा: single-stock tip: forward watch only (tips_tracker)  
  स्रोत: https://www.youtube.com/watch?v=soethk5JVBY
- **AI-79F80A** [जाँचा] Cipla Swing Buy: Buy near Rs 1417 on EMA cluster rebound with above-average volume and RSI > 60, SL Rs 1375, Target Rs 1525 (7-10 days hold)  
  नतीजा: single-stock tip → paper/tips.csv T019-T023 (tips_tracker score करेगा); नियम नहीं  
  स्रोत: https://www.youtube.com/watch?v=48CUlVx0Z5U
- **AI-55CAAA** [जाँचा] GAIL India Swing Buy: Buy near Rs 190 on fresh high breakout above 20 EMA with RSI ~70, SL Rs 180, Target Rs 205 (7-10 days hold)  
  नतीजा: single-stock tip → paper/tips.csv T019-T023 (tips_tracker score करेगा); नियम नहीं  
  स्रोत: https://www.youtube.com/watch?v=48CUlVx0Z5U
- **AI-145244** [जाँचा] HDFC Bank Swing Buy: Buy at Rs 808.15 on consolidation near highs after 200-day EMA reversal with RSI ~70, SL Rs 755, Target Rs 875 (7-10 days hold)  
  नतीजा: single-stock tip → paper/tips.csv T019-T023 (tips_tracker score करेगा); नियम नहीं  
  स्रोत: https://www.youtube.com/watch?v=48CUlVx0Z5U
- **AI-C79C5E** [जाँचा] Sun Pharma Swing Buy: Buy at Rs 1871.50 on consolidation above Rs 1790 breakout zone with key EMAs reclaimed and RSI ~61, SL Rs 1790, Target Rs 2025 (7-10 days hold)  
  नतीजा: single-stock tip → paper/tips.csv T019-T023 (tips_tracker score करेगा); नियम नहीं  
  स्रोत: https://www.youtube.com/watch?v=48CUlVx0Z5U
- **AI-0E2D3C** [जाँचा] SBIN Swing Buy: Buy at Rs 1135 on heavy volume rally to multi-month highs above Rs 1130 with RSI ~79 and steeply rising EMAs, SL Rs 1070, Target Rs 1200 (7-10 days hold)  
  नतीजा: single-stock tip → paper/tips.csv T019-T023 (tips_tracker score करेगा); नियम नहीं  
  स्रोत: https://www.youtube.com/watch?v=48CUlVx0Z5U
- **AI-A2A411** [जाँच बाकी] 5-Day Swing Alpha vs Nifty 500 Capital Rotation Rule: Audit portfolio holdings every 5 trading days against Nifty 500 index returns. Reduce capital allocation by 50% in stocks underperforming Nifty 500 over the past 5 da  
  स्रोत: https://www.youtube.com/watch?v=9DRRaq00dfU
- **AI-3BC782** [जाँच बाकी] Single Stock Position Sizing Cap & Default SL Guardrail: Cap allocation in any single stock at maximum 5% of total portfolio equity; if no explicit stop-loss is specified, automatically apply a default hard stop-loss of   
  स्रोत: https://www.youtube.com/watch?v=9DRRaq00dfU
- **AI-FFE2E6** [जाँच बाकी] Screen and buy stocks that have corrected >= 50% from their peak/All-Time High (ATH) when FII holding percentage increases quarter-on-quarter in the latest shareholding pattern.  
  स्रोत: https://www.youtube.com/watch?v=BmL3akLjUB4
- **AI-C9C32E** [जाँचा] Axis Bank Swing Buy: Buy at Rs 1342.40 with 7-10 days holding period, SL at Rs 1270, Target at Rs 1450 when stock holds firm above Rs 1310 post Oct low rally with RSI ~67.  
  नतीजा: single-stock tip → पहले से paper/tips.csv T015-T018  
  स्रोत: https://www.youtube.com/watch?v=HmK66ApdopU
- **AI-696C2B** [जाँचा] HDFC Bank Swing Buy: Buy near Rs 816.50 with 7-10 days holding period, SL at Rs 775, Target at Rs 880 following 200-day EMA reversal and RSI ~74.  
  नतीजा: single-stock tip → पहले से paper/tips.csv T015-T018  
  स्रोत: https://www.youtube.com/watch?v=HmK66ApdopU
- **AI-B7664D** [जाँचा] Tata Consumer Products Swing Buy: Buy near Rs 1117.50 with 7-10 days holding period, SL at Rs 1050, Target at Rs 1200 on key EMAs reclamation and RSI ~72.  
  नतीजा: single-stock tip → पहले से paper/tips.csv T015-T018  
  स्रोत: https://www.youtube.com/watch?v=HmK66ApdopU
- **AI-919F53** [जाँचा] Kotak Mahindra Bank Swing Buy: Buy at Rs 494.20 (transcript galat ho sakti hai) with 7-10 days holding period, SL at Rs 465, Target at Rs 535 on breakout above Rs 490 with steep EMAs and RSI ~76.  
  नतीजा: single-stock tip → पहले से paper/tips.csv T015-T018  
  स्रोत: https://www.youtube.com/watch?v=HmK66ApdopU
- **AI-32B22B** [जाँच बाकी] NBFC Asset Quality & Retail Expansion Screening Rule: Buy retail-focused NBFCs where total lending AUM grows > 25% YoY, Stage-3 (NPA) loans drop below 1.50%, credit costs drop YoY, and Net Interest Margins (NIM) remain s  
  स्रोत: https://www.youtube.com/watch?v=4C6kwRkqZso
- **AI-C5ADDE** [जाँच बाकी] Power Equipment / Capital Goods Order-to-Cash Conversion & Valuation Risk Filter: Avoid aggressive long entries in capital goods/power equipment stocks with elevated Trailing P/E (> 75x) if Operating Cash Flow to Net Pro  
  स्रोत: https://www.youtube.com/watch?v=4zXfimmK9to
- **AI-BA4D88** [जाँच बाकी] Relative Strength Healthcare High-Tight Setup: Buy Healthcare stocks that are within 5% of their 52-week high and trading above a rising 50-day moving average with higher-highs and higher-lows during a broader market pul  
  स्रोत: https://www.youtube.com/watch?v=YGmyTJnX-KU
- **AI-541783** [जाँच बाकी] Big-Tech IPO Year-1 Drawdown Avoidance/Short Rule: Avoid buying high-profile tech IPOs on day-1/week-1 pop, as major tech IPOs experience a maximum drawdown of 30% to 60% within their first 12 months of listing.  
  स्रोत: https://www.youtube.com/watch?v=YGmyTJnX-KU
- **AI-94BF9F** [जाँच बाकी] PSU Banks Single-Digit P/E Re-rating Value Screen: Screen and accumulate PSU Banks trading at single-digit P/E multiples (< 10x P/E) to capture potential 40-50% valuation re-rating as P/E expands to double digits.  
  स्रोत: https://www.youtube.com/watch?v=Ob9sg6FiJq4
- **AI-FFFD65** [जाँच बाकी] Daily-rebalanced leveraged ETFs (2x ya 3x, jaise TQQQ, NVDL) ko buy-and-hold ya lambi avadhi (>7 din) ke liye hold mat karo; volatile/sideways bazaar me volatility drag aur daily pro-cyclical rebalance ki wajah se capita  
  स्रोत: https://www.youtube.com/watch?v=11Zqjd1miuE
- **AI-6B2F90** [जाँच बाकी] Post-Earnings Surprise Whisper Threshold Rule: Long entry tabhi lo jab quarterly EPS actual release Analyst Consensus EPS + Historical Beat Margin % (Whispered Earnings) dono ko beat kare, kyunki sirf consensus beat karn  
  स्रोत: https://www.youtube.com/watch?v=0pTXwulvxzA
- **AI-3BF937** [जाँच बाकी] Mega-Cap Fast-Track Index Inclusion Front-Running Setup: Buy mega-cap IPO shares on day 1-2 post-listing ahead of scheduled fast-track index inclusion (Day 5 for CRSP/FTSE, Day 10 for MSCI, Day 15 for Nasdaq 100), and ex  
  स्रोत: https://www.youtube.com/watch?v=2tkXhYsGge0
- **AI-DFFB95** [जाँच बाकी] Young investors ke liye early career me 2.0x equity leverage se portfolio start karke retirement ke paas leverage ko 1.0x par unwind karna (Diversification Across Time Leveraged Lifecycle Model).  
  स्रोत: https://www.youtube.com/watch?v=3u-mP3C26mg
- **AI-99630C** [जाँच बाकी] Retail Shareholder 10x Surge Forensic Dump Indicator: Avoid or exit stocks immediately if total retail shareholder count increases 10x (e.g. 40,000 to 400,000) within 3 quarters while promoter and FII holdings decrease b  
  स्रोत: https://www.youtube.com/watch?v=-kipd9eIIPk
- **AI-25BE17** [जाँच बाकी] Windfall / Temporary Earnings Spike Exclusion Rule: Exclude or exit companies showing 300%+ short-term PAT surges caused by one-off events (e.g., pandemic medical spikes, single-commodity supply price shocks) that lack m  
  स्रोत: https://www.youtube.com/watch?v=2bDua8Lmc48
- **AI-15BD21** [जाँच बाकी] Include only stocks trading at a price‑to‑book discount versus their subsector average.  
  स्रोत: https://www.youtube.com/watch?v=2oEciatct24
- **AI-80411B** [जाँच बाकी] Enter a position when both the technical filters (52‑week high proximity, OBV increase) and fundamental indicators (top‑line growth, net‑income growth, strong order book, sector catalyst) confirm a breakout.  
  स्रोत: https://www.youtube.com/watch?v=2oEciatct24
- **AI-2B3D0E** [जाँच बाकी] Peter Lynch Quote Exit Trigger: Jab koi multi-fold return dene wala stock mainstream media headlines me 'Hot Stocks to Buy Now' ban kar aane lage, tab stock ko sell/exit kar dein.  
  स्रोत: https://www.youtube.com/watch?v=01cBibuJijo
- **AI-093C0C** [जाँच बाकी] Do not buy penny stocks priced below ₹10  
  स्रोत: https://www.youtube.com/watch?v=5gCh_fAOWYM
- **AI-EA3EB7** [जाँच बाकी] Initial investment per idea between ₹1,000 and ₹5,000  
  स्रोत: https://www.youtube.com/watch?v=5gCh_fAOWYM
- **AI-B46AF0** [जाँच बाकी] Intraday target order lagate waqt agar target price kisi round psychological integer (jaise 4500, 4600, 4700) ke paas aa raha ho to target limit order round level se Rs 1 se Rs 2 pehle lagayein.  
  स्रोत: https://www.youtube.com/watch?v=-7ty8RhYIWc
- **AI-FEC274** [जाँच बाकी] Trading Trend-Following & Affordable Loss Rule: Short-term trading me sirf broad market trend ke saath trade karein, specific percentage target ka guess mat lagayein, aur utna hi loss lein jitna dubara trade karne ke liy  
  स्रोत: https://www.youtube.com/watch?v=-TNZcXjzPyg
- **AI-9E1FDA** [जाँच बाकी] Low Retail / High Institutional Ownership Strategy: Go long on stocks where retail shareholder allocation is < 10% and combined institutional/HNI/promoter holding dominates (> 80-90%).  
  स्रोत: https://www.youtube.com/watch?v=-VFjQijIMww
- **AI-214DA4** [जाँच बाकी] 50 EMA breakout candle agar bahut choti ho aur volume low ho to breakout valid hone par bhi immediate entry lene se bachein jab tak volume expansion na dikhe  
  स्रोत: https://www.youtube.com/watch?v=10SwCXmeTyE
- **AI-7643E8** [जाँच बाकी] 30-Trade Capital Division & Dynamic Leverage Position Sizing Rule: Account capital ko minimum 30 trades me divide karke per trade max risk 2.0% se 3.33% rakhein. Required Position Size = (Account Capital * Risk %) / |Ent  
  स्रोत: https://www.youtube.com/watch?v=1YfnWvrPDxg
- **AI-BF41FA** [जाँच बाकी] Impulse Pullback Position Sizing Rule: Trading capital ko max 30 equal slots (har position me max 3.33% capital) me split karein; agar sabhi 30 slots full hon to naye buy signals skip karein.  
  स्रोत: https://www.youtube.com/watch?v=2AG5N6NhSEw
- **AI-4A9E44** [जाँच बाकी] 1-Hour Triple EMA (30-50-100) with Break of Structure (BOS) Swing Strategy: Buy when 30 EMA > 50 EMA > 100 EMA and price breaks the retest swing high with 2 candle closes. Short when 30 EMA < 50 EMA < 100 EMA and price b  
  स्रोत: https://www.youtube.com/watch?v=3J_MIARu9BE
- **AI-8F1ED0** [जाँच बाकी] 52-Week High Non-Defensive Swing Strategy: Buy non-defensive sector stocks (Industrials, Chemicals, Metals, Financials) within 0-10% of 52-week high when 2-hour chart 30 MA > 100 MA and price > Supertrend (10, 5).  
  स्रोत: https://www.youtube.com/watch?v=3R0CARx0jGA
- **AI-AF7EB2** [जाँच बाकी] Second-Attempt ATH Breakout Re-Entry Rule: If a 52-week high trade stops out with a minor loss (~2.5-3%) and the stock re-breaches ATH with fresh 2-hour 30/100 MA and Supertrend (10, 5) alignment, re-enter as the 2nd att  
  स्रोत: https://www.youtube.com/watch?v=3R0CARx0jGA
- **AI-4B42E2** [जाँच बाकी] ADX > 30 Trend Strength Filter for 52-Week High Swing Trades: Filter and enter 52-week high swing setups only when 2-hour ADX is above 30 to increase trade win-rate.  
  स्रोत: https://www.youtube.com/watch?v=3R0CARx0jGA
- **AI-563F13** [जाँच बाकी] Trade sirf Price Action aur Volume-based Market Sentiment par lo, apni rai (opinion) par nahi; jab price view ko galat sabit kare to turant pehla loss lekar exit karo ('First loss is your best loss').  
  स्रोत: https://www.youtube.com/watch?v=417fzjuOI8A
- **AI-B69F6B** [जाँच बाकी] Fast Grower Saturation & Institutional Crowding Exit Trigger: Fast Grower (20-25% growth) stock se exit karein jab Wall Street institutional saturation aur valuation stretch ke signs dikhein.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-899865** [जाँच बाकी] Slow Grower Profit Target & Market Share Decay Exit Rule: Slow Grower (2-4% growth) stocks me 30% se 50% price appreciation par profit book karein, ya 2 saal continuous market share loss par exit karein.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-C721BC** [जाँच बाकी] Cyclical Stock Inventory Red-Flag & Expansion Exit Rule: Cyclical stocks (Autos, Metals, Chemicals) me exit signal tab milta hai jab inventories sales se tez badhne lagein ya capital spending double ho jaye.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-AE84E7** [जाँच बाकी] Turnaround Stock Inventory-to-Sales Divergence Exit Rule: Turnaround stocks se exit karein jab unki inventory quarterly sales growth rate se 2 guna (2x) raftaar se badhne lage.  
  स्रोत: https://www.youtube.com/watch?v=4soyCVZkL3o
- **AI-6B1FE7** [जाँच बाकी] Per-Trade Risk Percentage Position Sizing Rule: Har single trade mein total portfolio capital ka sirf 1% se 3% risk karein (Futures/Options mein 1% capital risk, Cash mein max 3%). Position Size (Rupees) = (Total Capital  
  स्रोत: https://www.youtube.com/watch?v=1AH3jnUBRMo
- **AI-4454C2** [जाँच बाकी] High Volume Bullish Breakout Candle 15-Min Confirmation Entry: Screener se mile breakout stock me 15-minute candle jab high-volume candle ke high ke upar close kare (ya inside bar consolidation ke baad high break kare),   
  स्रोत: https://www.youtube.com/watch?v=3OPfKRN6lVI
- **AI-2692AA** [जाँच बाकी] High Volume Bearish Candle Reversal & Short-Covering Setup: Screener me agar heavy volume red selling candle bane to uska high aur low zone mark karein; low ke neeche nikalne par short trade lein, aur high ke upar gap-up  
  स्रोत: https://www.youtube.com/watch?v=3OPfKRN6lVI
- **AI-745ECE** [जाँच बाकी] Intraday trading me ek din me maximum 2 entries lein, sirf 1 stock chuno, fixed position sizing rakho aur strict 2-3 Rs hard stop-loss follow karo.  
  स्रोत: https://www.youtube.com/watch?v=4U9sZUw0msc
- **AI-15800C** [queue में नहीं] Avoid hot stocks that are in the news and widely discussed  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-5222F1** [queue में नहीं] Prefer stocks with low institutional ownership (institutions own less than majority)  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-529072** [queue में नहीं] Prefer stocks with low analyst coverage  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-1D0BA2** [जाँच बाकी] Look for companies that have negative rumors but solid fundamentals  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-B4C5AC** [queue में नहीं] Avoid companies whose revenue depends on a few customers (high client concentration)  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-47F678** [queue में नहीं] Avoid stocks with excessively high P/E ratios  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-040F59** [queue में नहीं] Avoid stocks that are doing many acquisitions  
  स्रोत: https://www.youtube.com/watch?v=5MixcTZmZwA
- **AI-A5D87E** [जाँच बाकी] Pre-Breakout Higher-Low Accumulation Strategy: Low-volume price dip ke baad high-volume resistance breakout par entry lein  
  स्रोत: https://www.youtube.com/watch?v=5-GdbmkR7Ik
- **AI-3485CF** [जाँच बाकी] Post-Earnings Pre-Breakout Swing Setup: 2-mahine low volume consolidation + higher lows ke baad entry >180, SL 160, Target 220  
  स्रोत: https://www.youtube.com/watch?v=5-GdbmkR7Ik
- **AI-74E75E** [जाँच बाकी] High PE (>50-100x) stocks tabhi investable hote hain jab agle 2-4 saalon me earnings doubling (>35-40% PAT CAGR) visible ho, varna growth slowdown par stock sharply de-rate hota hai.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-72F812** [जाँच बाकी] Free Cash Flow (FCF) Conversion Filter: FCF/PAT > 100% wali asset-light companies me long position accumulate karein aur persistent negative OCF/FCF + badhte debt wale stocks ko avoid karein.  
  स्रोत: https://www.youtube.com/watch?v=5lQlA5unNew
- **AI-8FBD8C** [जाँचा] Market Crash Index Accumulation Strategy: Market panic/crash ke dauran cheap individual stocks buy karne ki jagah broad market index ETFs me bulk/dip buying karein.  
  नतीजा: r135/r151: index on drawdown ≈ normal, crashed stocks worse (surv-free −2.6) → index > stocks सही पर timing edge नहीं  
  स्रोत: https://www.youtube.com/watch?v=66CibydGEJA
- **AI-0CE504** [जाँच बाकी] Investing.com 3-Timeframe (Daily + Weekly + Monthly) Screener Alignment Swing Strategy: Swing trade me enter karne se pehle screening par Daily, Weekly, aur Monthly teeno timeframes ki rating check karein; jab teeno par   
  स्रोत: https://www.youtube.com/watch?v=6VClO4SWOyE
- **AI-E6B4F9** [जाँच बाकी] No-Price-Target Compounding Hold Rule: Stock buy karte waqt koi fixed target price (jaise +40% ya +100%) na rakhein; jab tak business ki earning capacity aur moat strong hai, position ko indefinitely hold karein.  
  स्रोत: https://www.youtube.com/watch?v=7Z6x-Ov1smU
- **AI-A1A462** [queue में नहीं] Weak Business Preferred/Fixed-Yield Avoidance Rule: Mediocre ya uncompetitive underlying business ki preferred stock, convertibles ya debt securities ko sirf high coupon yield ya attractive financial terms ke lalach me n  
  स्रोत: https://www.youtube.com/watch?v=7Z6x-Ov1smU
- **AI-0FF41D** [जाँच बाकी] Cyclical Stock Valuation Inversion Rule: For cyclical stocks (Autos, Metals, Commodities), do not buy at low P/E ratios as low P/E signals peak earnings cycle (exit trigger); accumulate/buy at high or negative P/E ratios  
  स्रोत: https://www.youtube.com/watch?v=7qDoi1U1XZw
- **AI-9AEE41** [जाँच बाकी] Avoid stocks trading above 70x earnings (P/E > 70)  
  स्रोत: https://www.youtube.com/watch?v=7E772mDH_Fw
- **AI-323052** [जाँच बाकी] Select stocks with debt-to-equity ratio < 0.5 or negligible debt  
  स्रोत: https://www.youtube.com/watch?v=7E772mDH_Fw
- **AI-61D5F9** [जाँच बाकी] Give preference to stocks held by >30 mutual funds as a confidence signal  
  स्रोत: https://www.youtube.com/watch?v=7E772mDH_Fw
- **AI-C8D2CB** [queue में नहीं] Avoid high‑valuation manufacturing stocks even if growth is strong; wait for price pull‑back before entry  
  स्रोत: https://www.youtube.com/watch?v=7E772mDH_Fw
- **AI-7555C1** [जाँच बाकी] Buy public‑sector banks (PSBs) and stocks that are announced for government disinvestment; hold for 3‑4 years after the disinvestment to capture the post‑sale upside.  
  स्रोत: https://www.youtube.com/watch?v=7sZwr9waTGY
- **AI-CDF270** [queue में नहीं] Do NOT use Open Interest as a primary signal for option buying; trade ATM strikes based on other technical or fundamental signals and avoid overnight holding of bought options  
  स्रोत: https://www.youtube.com/watch?v=1K5VzZbs8Yg
- **AI-6F4268** [जाँचा / बेकार] Daily 25/55 EMA Bullish Crossover + RSI >= 40 + Market Cap > 10,000 Cr Filter  
  नतीजा: = DHAN-14: FAIL target 31.6%, last 2y -0.66%/trade (r048) बेकार  
  स्रोत: https://www.youtube.com/watch?v=LpCo69ZZBRg
- **AI-BB9F9D** [जाँचा / बेकार] Buy Glenmark Pharma on consolidation breakout with 3x 20-week avg volume and strong multi-timeframe RSI  
  नतीजा: same as AI-44FE2E: 3x volume condition worse → बेकार  
  स्रोत: https://www.youtube.com/watch?v=G_E1uOB_I8w
- **AI-062853** [जाँचा / बेकार] Hurst Exponent Stock Selection Filter (Trend Following vs Mean Reversion)  
  नतीजा: r058: Hurst>0.55 + 6m momentum top30% -> 1m excess +0.87% (plain momentum +0.51), all eras; reversion in H<0.45 -0.08% बेकार. अभी analysis में (trend half)  
  स्रोत: arx_2504_07021v1_polyspectral_mean_based_time_series_clusterin.txt
- **AI-85529D** [जाँचा / बेकार] All-Round Wealth Creator 3-Factor Composite Ranking Screen: Select top stocks with lowest Composite Rank Sum = Rank(Absolute Wealth Created in 5 yrs) + Rank(5-Yr Price CAGR) + Rank(Outperformance Persistence Count)  
  नतीजा: composite: तीनों हिस्से (CAGR, consistency) अलग-अलग बेकार; mcap इतिहास नहीं  
  स्रोत: motilal_wcs_26_2016_21.txt
- **AI-13F158** [जाँचा / बेकार] Failed Breakout Recovery & ATH Re-Breakout Strategy (Weekly Timeframe)  
  नतीजा: r123: बेकार  
  स्रोत: https://www.youtube.com/watch?v=KE1YPxoCiwg
- **AI-A52216** [जाँचा / बेकार] 1.5-Year Range Reversal Breakout with Pre-Breakout Extension Retest Rule  
  नतीजा: r123 जैसा (range breakout) — बेकार/analysis देखो r123  
  स्रोत: https://www.youtube.com/watch?v=KE1YPxoCiwg
- **AI-59012A** [जाँचा / बेकार] Go long when Triple EMA (5-15-50 or 9-30-100) is bullishly aligned, Stochastic RSI crosses up from oversold (<20), and ADX is sloping upward; exit when Stochastic RSI reaches overbought (>80) and crosses down.  
  नतीजा: duplicate of i65/r043 (Triple EMA + StochRSI + ADX) → बेकार (target 35%, recent 24%)  
  स्रोत: https://www.youtube.com/watch?v=9fq1eBj_9Ok
- **AI-14BEFA** [जाँचा / बेकार] Rotate capital from Smallcaps to Large Caps when Nifty Smallcap 250 relative outperformance over Nifty 50 exceeds 17%-18% due to mean reversion.  
  नतीजा: r088 बेकार  
  स्रोत: https://www.youtube.com/watch?v=yJD92-AeZ0U
- **AI-70CFA2** [जाँचा / बेकार] Strong Support level par high volume ke saath bane Bullish Engulfing pattern par long (buy) position lein; low volume hone par trade avoid karein.  
  नतीजा: r080 बेकार: 20d excess -0.73, 2R target 28.6%  
  स्रोत: https://www.youtube.com/watch?v=gRr6V7zfbAA
- **AI-5EF465** [जाँचा / बेकार] Strong Resistance level par high volume ke saath bane Bearish Engulfing pattern par short (sell) position lein; low volume hone par sell entry avoid karein.  
  नतीजा: r080 बेकार: relative -0.63 पर raw +1.64% (short घाटा)  
  स्रोत: https://www.youtube.com/watch?v=gRr6V7zfbAA
- **AI-FD88E6** [जाँचा / बेकार] Laggard FMCG Sector Contra Swing Setup: Avoid buying overextended sectors (+20% in 1 month); instead, buy quality FMCG laggard stocks (10% below ATH) showing emerging positive momentum for a 1-2 month swing holding perio  
  नतीजा: r082: sector +20% month -> next 63d vs mkt -0.03 (N134) => avoid rule बेकार; laggard FMCG part untested (FMCG-01 r072)  
  स्रोत: https://www.youtube.com/watch?v=EIi151qkNv4
- **AI-CD042A** [जाँचा / बेकार] Multi-Tier Trailing Stop-Loss & Breakeven Rule: Set initial SL at 5%. Trail SL to Breakeven (0%) at +5% profit (+1R), trail higher at +10% profit (+2R), or exit EOD if price closes below the 5-day moving average low (5 D  
  नतीजा: r088 बेकार  
  स्रोत: https://www.youtube.com/watch?v=9DRRaq00dfU
- **AI-F2803C** [जाँचा / बेकार] Daily timeframe par un stocks me swing long position lo jisme: Price > 20 EMA, 20 EMA > 50 EMA, Price > Supertrend, ADX > 20 aur ADX > ADX[1], RSI 55-70 ke beech, 12-day Return > 5%, Volume unusual/high, QoQ FII & DII st  
  नतीजा: r088 बेकार  
  स्रोत: https://www.youtube.com/watch?v=G_o3hSSwkVo
- **AI-7C69F9** [जाँचा / बेकार] Post-IPO Price Discovery Wait Rule: IPO listing ke turant baad stock buy mat karo; pehle 2-4 hafton tak price volatility aur insider profit-taking shant hone ka intezaar karo.  
  नतीजा: r124: बेकार  
  स्रोत: https://www.youtube.com/watch?v=GYd8BILHxMo
- **AI-170144** [जाँचा / बेकार] Bade IPOs pe pehle din buy mat karo; pehle saal me 30% se 50% drawdown (seasoning window) aane par hi positional entry lo.  
  नतीजा: r124: बेकार  
  स्रोत: https://www.youtube.com/watch?v=H709wTcFPo8
- **AI-AD4AF0** [जाँचा / बेकार] Morning Star Bullish Reversal Setup with Specific SL Rule  
  नतीजा: r141: Morning Star 2R hit 27.5%, +0.66 vs random +2.35 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1wDAhDZUP3k
- **AI-3E7923** [जाँचा / बेकार] Inverted Head and Shoulders Bullish Breakout Setup  
  नतीजा: r141: Inverse H&S (zigzag 8%) +3.14 vs random same geometry +4.59; last6m −0.5 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1wDAhDZUP3k
- **AI-A2C442** [जाँचा / बेकार] Fibonacci Pivot Point R1/R2 Breakout Strategy  
  नतीजा: r141: Fib pivot R1 breakout + volume, intraday net −0.65 (R2)/−0.31 (R3) → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1wDAhDZUP3k
- **AI-B67AA6** [जाँचा / बेकार] RSI 60-80 Momentum Swing Strategy  
  नतीजा: r141: RSI 60→80 win 28.5%, avg +0.75 (Nov23+ +0.12) → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1wDAhDZUP3k
- **AI-CCB9CC** [जाँचा / बेकार] Confluence Breakout Setup: Pivot Point + RSI 60 + 5-Day Volume High  
  नतीजा: r141: Confluence win 32%, +2.73 (21d), Nov23+ +0.16, last6m −1.07 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1wDAhDZUP3k
- **AI-510693** [जाँचा / बेकार] Filter stocks that are within 0‑3% of their 52‑week high.  
  नतीजा: component of r097 52wH 0-3% (OBV/52wH) → बेकार  
  स्रोत: https://www.youtube.com/watch?v=2oEciatct24
- **AI-FF18C3** [जाँचा / बेकार] Select stocks with a positive one‑week change in On‑Balance Volume (OBV).  
  नतीजा: r097: OBV filter बेकार  
  स्रोत: https://www.youtube.com/watch?v=2oEciatct24
- **AI-932F1A** [जाँचा / बेकार] Techno-Funda 200 DMA Entry Setup: Fundamentally screened quality stocks (Nifty 50, Nifty 100, or Midcap 50) me daily chart par 200 DMA ke paas aane par buy/long position lein.  
  नतीजा: r142: top-100 200DMA touch avg +0.4..0.7 vs random large-cap +1.0..2.6 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=-EcsEA0GevM
- **AI-318803** [जाँचा / बेकार] 4-Hour / Daily Heikin Ashi chart par 50 EMA breakout + Volume MA expansion + RSI > 50 hone par long (buy) position lein aur 20 EMA breakdown par exit karein  
  नतीजा: r132: HA50 breakout avg +0.75 vs random uptrend +1.41, हर दौर बुरा → बेकार  
  स्रोत: https://www.youtube.com/watch?v=10SwCXmeTyE
- **AI-455A2C** [जाँचा / बेकार] 4-Hour / Daily Heikin Ashi chart par 50 EMA breakdown + Volume MA expansion + RSI < 50 hone par short position lein aur 20 EMA breakout par exit karein  
  नतीजा: r132: long mirror (AI-318803) बेकार; short delivery में नहीं → बेकार  
  स्रोत: https://www.youtube.com/watch?v=10SwCXmeTyE
- **AI-1DA31E** [जाँचा / बेकार] 21 EMA Pullback Reversal Long Setup: Jab price 21 EMA ke upar candle close kare aur uske baad ek red pullback candle bane (jo 21 EMA ke neeche close na ho), tab agle 2-3 candles ke andar us red candle ka High breakout ho  
  नतीजा: r132: 21EMA pullback 2R hit 26%, net −0.80 vs random −0.08 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1YfnWvrPDxg
- **AI-D0569F** [जाँचा / बेकार] 21 EMA Pullback Reversal Short Setup: Jab price 21 EMA ke neeche candle close kare aur uske baad ek green pullback candle 21 EMA ke neeche hi bane, tab agle 2-3 candles ke andar us green candle ka Low breakdown hote hi S  
  नतीजा: r132: long mirror बेकार (hit 26%); short side intraday-only, test नहीं → बेकार  
  स्रोत: https://www.youtube.com/watch?v=1YfnWvrPDxg
- **AI-FC849B** [जाँचा / बेकार] Heikin Ashi + Stochastic Bullish Reversal Strategy: Jab Stochastic oversold zone (<20) me ho aur weak downtrend me HA Doji candle bane, tab 2 लगातार green HA candles (sirf upper wick, zero lower wick) banne par Long entr  
  नतीजा: r132: HA+Stoch 2R hit 21%, avg +0.61 vs random +2.04, 2021-26 −0.55 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=2G78zkuQSc0
- **AI-AE1614** [जाँचा / बेकार] Heikin Ashi + Stochastic Bearish Reversal Strategy: Jab Stochastic overbought zone (>80) me ho aur weak uptrend me HA Doji candle bane, tab 2 लगातार red HA candles (sirf lower wick, zero upper wick) banne par Short entry  
  नतीजा: r132: long mirror बेकार → बेकार  
  स्रोत: https://www.youtube.com/watch?v=2G78zkuQSc0
- **AI-641932** [जाँचा / बेकार] Multi-Week Consolidation Breakout Filter: Prefer 52-week high trades in stocks breaking out after at least 9-10 weeks of consolidation rather than stocks making continuous daily new highs.  
  नतीजा: duplicate r097 (52wH long base vs fresh: no edge) → बेकार  
  स्रोत: https://www.youtube.com/watch?v=3R0CARx0jGA
- **AI-9313DC** [जाँचा / बेकार] F&O Weekly 10-Week Low Reversal Swing Setup with 2x Daily ATR SL and 2-Week Low Trailing Stop-Loss  
  नतीजा: r113 बेकार: +1.45 vs random +0.90 पर 2021-26 +0.88 vs +1.23, Nov23+ +0.06 vs +0.37  
  स्रोत: https://www.youtube.com/watch?v=3ReWTQwp6gI
- **AI-F99935** [जाँचा / बेकार] Baseline F&O Weekly 10-Week Low Reversal Setup with Fixed 5% Stop-Loss and 15% Target  
  नतीजा: r113 बेकार: target hit 27%, avg +0.59 vs random +0.93  
  स्रोत: https://www.youtube.com/watch?v=3ReWTQwp6gI
- **AI-AEAD66** [जाँचा / बेकार] MTF Bearish Trap Swing Short Strategy: Weekly chart par Previous Week High (PWH) mark karein. Jab Daily candle PWH ke upar jaakar dobara PWH ke neeche close de de, tab 15-min chart par highest high se pehle bane us swing  
  नतीजा: r116 short mirror: net -0.40 vs -0.45 -> बेकार  
  स्रोत: https://www.youtube.com/watch?v=1AH3jnUBRMo
- **AI-5683C0** [जाँचा / बेकार] MTF Bullish Trap Swing Long Strategy: Weekly chart par Previous Week Low (PWL) mark karein. Jab Daily candle PWL ke neeche jaakar dobara PWL ke upar close de de, tab 15-min chart par lowest low se pehle bane us swing hig  
  नतीजा: r116 PW-TRAP daily proxy: T1 hit 45%, net -0.07 vs random -0.28 -> बेकार  
  स्रोत: https://www.youtube.com/watch?v=1AH3jnUBRMo
- **AI-2A04B0** [जाँचा / बेकार] Unusual Volume Breakout Chartink Screener Filter: Select stocks where Daily Volume > 2 * 20 Volume SMA, Daily Volume > each of previous 5 days volume, Daily Close > Yesterday High, Daily Low > Yesterday High, Daily Close  
  नतीजा: r142: volume-gap breakout ≈/worse than random; gap-up low-volume better → बेकार  
  स्रोत: https://www.youtube.com/watch?v=3OPfKRN6lVI
- **AI-A153EB** [जाँचा / बेकार] Chartink 6-Filter Pre-Breakout Swing Screener: Screen stocks where Daily High is between 0.95x and 1.05x of 252-day High, Daily Volume > 100,000, Market Cap > Rs 500 Cr, Daily Change > 0%, and Latest Quarter Net Profit >  
  नतीजा: r156: pre-breakout (बिना PAT) +0.1..0.4 vs control, hit 40% → बेकार  
  स्रोत: https://www.youtube.com/watch?v=5d8J2KmKCKg
- **AI-36083C** [जाँचा / बेकार] StockEdge 5x Delivery Volume ATH Breakout Swing Strategy: Market Cap > 100 Cr, Daily Change > 0%, Delivery Qty >= 10,000, aur Delivery Times >= 5x wale stocks me ATH/base breakout candle par long entry lein; target 30% g  
  नतीजा: r148: 5x delivery ATH ≤ low-delivery ATH control, hit30 13-26% → बेकार  
  स्रोत: https://www.youtube.com/watch?v=64dXs6f8Sq4
- **AI-31C2FB** [जाँचा / बेकार] Large-Cap vs Mid/Small-Cap Breakout Entry Filter: Large-cap stocks me 5x delivery ATH breakout aane par immediate entry na lein, Support/Retest level par dip buy karein; Mid/Small-cap stocks me breakout par direct entry   
  नतीजा: r148: large-cap retest +3.6 vs immediate +3.4 (n176) → बेकार  
  स्रोत: https://www.youtube.com/watch?v=64dXs6f8Sq4
- **AI-71C658** [जाँचा / बेकार] Mid/Small-Cap 23 EMA + 5-Day Flat Supertrend Swing Base Breakout Strategy: Buy on daily candle close above 5-day flat Supertrend high after Red-to-Green flip; SL at range low, Exit at +10%/+20% or daily close below 23 EM  
  नतीजा: r132b: T10 hit 35.7% (Nov23+ 28%), avg +0.60 vs random +0.24 पर Nov23+ −0.40 → बेकार  
  स्रोत: https://www.youtube.com/watch?v=6B8SuTq1UOw
- **AI-B7BE50** [जाँचा / बेकार] Uptrend mein chal rahe stock mein jab price correction karke 50 Daily EMA ke paas support lene aaye aur wahan se bounce kare, tab re-entry ya accumulation buy karein.  
  नतीजा: r122 बेकार  
  स्रोत: https://www.youtube.com/watch?v=7ASY4PtZUTQ
- **AI-53D37E** [जाँचा / बेकार] Super Trend green (bullish) hone par jab daily candle Pivot Point ke R1 level ke upar close kare to Nifty stocks me long position lein  
  नतीजा: r156: ST+R1 = random uptrend → बेकार  
  स्रोत: https://www.youtube.com/watch?v=7Onpd8iMXpQ
- **AI-16C2CD** [जाँचा / बेकार] Super Trend green status me jab price central Pivot Point (P) ke upar close kare tab alternative swing long entry lein  
  नतीजा: r156: ST+P = random → बेकार  
  स्रोत: https://www.youtube.com/watch?v=7Onpd8iMXpQ
- **AI-A8AB10** [जाँचा / बेकार] Relative Strength (Bharat Trader) Zero-Line Daily Crossover Entry & Exit Strategy: On Daily chart of fundamentally filtered stock, apply 'Relative Strength of Stock by Bharat Trader' indicator. Buy when RS line crosses a  
  नतीजा: r156: RS zero cross worse than random same-exit → बेकार  
  स्रोत: https://www.youtube.com/watch?v=7qDoi1U1XZw
