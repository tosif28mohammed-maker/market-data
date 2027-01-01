<!-- ROBOT-AI (gemini-3.7-flash) 2027-01-01 07:21 UTC — dost-Claude ki jagah muft AI ne padha; bharosa thoda kam, Claude test karke hi maanega -->
### Video 1: 082: Machine Learning With Kris Longmore [AUDIO ONLY] | Better System Trader | 0syNgsd635M
Useful: YES
A. Key points
1. Machine learning should be used to extract insights that serve as a proxy for future price fluctuations, not raw curve fitting.
2. Standard K-fold cross-validation should generally be avoided in financial time-series data because it assumes stationary, independent, and identically distributed (IID) partitions, causing lookahead leakage.
3. Regularization is crucial at the algorithm level to shrink parameters/coefficients and force models to learn underlying relationships rather than noise.
4. Binary decisions based solely on simple walk-forward metrics can create strategy-level overfitting; data-mining bias (testing 100 random variations to find top 1%) is more dangerous than classic model overfitting.

B. Rules
- Rule: Avoid K-Fold Cross Validation in Financial Time-Series / Type: other / Market: Any / Timeframe: Any / Entry: N/A / Stop: N/A / Exit: N/A / Conditions: When validating ML models on financial time-series, do not use standard shuffled K-fold cross-validation; use purged, combinatorial, or sequential walk-forward splits / Data needed: Historical price series / Testable: yes / Claim: Standard K-fold introduces lookahead bias and produces false out-of-sample performance / Clarity: high

C. Forecasts to track
- None.

D. Your comment
Emphasizes that standard ML cross-validation fails in finance due to auto-correlation and non-stationarity. The explicit warning about data-mining bias across 100+ systems is a critical sanity check for quant algorithmic research.

---

### Video 2: Session 1: Introduction to class | Aswath Damodaran | CgNbYWCAlKk
Useful: NO
One line why: Academic university course introductory syllabus lecture discussing grading, class structure, and general valuation concepts without testable trading or investing rules.

---

### Video 3: Three Qualities of Successful Stock Investor | Lesson from One Up on Wall Street by Peter Lynch | Sami Khan Insights | FD1kj-aIEeE
Useful: YES
A. Key points
1. Peter Lynch achieved a 29.2% annualized return managing the Magellan Fund, doubling the S&P 500 performance over that tenure.
2. Holding horizon must be long-term: invest with at least a 3 to 5-year perspective, ensuring invested funds will not be needed in 3 to 4 months.
3. Investors must endure severe market and macroeconomic drawdowns (recessions, geopolitical crises) as long as the underlying company is solvent and growing.

B. Rules
- Rule: Peter Lynch Long-Term Capital Allocation Filter / Type: investing / Market: Equities / Timeframe: 3 to 5 years / Entry: Buy shares of fundamentally strong, growing companies during drawdowns/normal times / Stop: Company insolvency / bankruptcy risk or fundamental deterioration (no mechanical stop) / Exit: Hold for at least 3 to 5 years through market recessions; exit if business fails / Conditions: Capital deployed must be surplus money not required for living expenses for at least several years / Data needed: Fundamental balance sheet solvency, revenue/earnings growth / Testable: partly / Claim: Peter Lynch delivered ~29.2% annualized return over his fund management career / Clarity: medium

C. Forecasts to track
- None.

D. Your comment
Focuses on behavioral duration matching, requiring a minimum 3 to 5-year horizon for equity allocations. While a sound qualitative principle, it lacks quantitative entry/exit execution triggers.

---

### Video 4: Digital Payment पर RBI का बड़ा फैसला, UPI Refund में देरी पर रोज 100 रुपए मुआवजा | Zee Business | SFbsx-5sUDA
Useful: NO
One line why: News report on Reserve Bank of India consumer banking regulations (UPI/IMPS/ATM refund timelines and compensation) with zero trading or market investment strategies.

---

### Video 5: Open Interest Indicator Explained | OI, Change in OI & Multi OI | Dhan ⚡ | ZAcB9F-Mc_Y
Useful: YES
A. Key points
1. Plot Open Interest (OI) alongside a 100-period moving average directly on index futures charts (Nifty, Bank Nifty, Sensex).
2. Sharp upward spikes in Change in Open Interest (tracked on 5-minute and 1-hour charts) signal an imminent major directional expansion.
3. Overlaying OI technical indicators directly on price charts allows breakout anticipation before option chain updates reflect it.

B. Rules
- Rule: 100-MA Open Interest Surge Breakout / Type: intraday / Market: Index Futures (Nifty, Bank Nifty, Sensex) / Timeframe: 5-minute or 1-hour / Entry: Enter directional breakout when price breaks support/resistance while Change in OI sharply surges above its 100-period MA / Stop: number not given / Exit: number not given / Conditions: Sharp expansion in Change in OI plotted with 100-period Moving Average on futures / Data needed: Index Futures 5m/1h intraday data with OI and Change in OI / Testable: partly / Claim: Sharp surge in Change in OI signals a high-probability explosive move / Clarity: medium

C. Forecasts to track
- None.

D. Your comment
Combines a 100-period moving average on the raw Open Interest indicator to quantitatively filter unusual liquidity buildup. The setup lacks predefined exit and stop-loss criteria.

---

### Video 6: 050: The work of Nelson Freeburg and what we can learn about model development. [AUDIO ONLY] | Better System Trader | _Q8_ApqWvU0
Useful: YES
A. Key points
1. Any long-term trend following strategy that delivers ~15% annualized returns historically undergoes at least a 50% equity drawdown.
2. Relative Strength Growth Model: Go long equity markets when the Rate of Change (ROC) of Growth closes above Value for at least 2 consecutive bars.
3. Nelson Freeburg Market Breadth Ratio Filters: S&P 100 relative to S&P 500 (OEX/SPX) must be above its 50-period SMA, and Nasdaq composite relative to S&P 500 (Nasdaq/SPX) must also be above its 50-day SMA.
4. Quantitative models require a voting mechanism (e.g., 4 out of 6 indicator filters must turn green) to trigger execution.
5. Systems with 14 to 20-day average holding periods should use opposite-direction volatility breakouts as money-management exit overlays (cutting long exposure during sudden liquidation events).
6. Out-of-sample models tested across 20 years with 17 profitable years will typically degrade to ~65% real-time efficacy. Short-term price models require at least 300+ trade samples.

B. Rules
- Rule: Nelson Freeburg Growth vs Value Relative Strength Engine / Type: positional / Market: US Equities (Indices / ETFs) / Timeframe: Daily / Entry: Buy Long when Growth ROC crosses and closes above Value ROC for 2 consecutive bars, PROVIDED OEX/SPX ratio > 50-day SMA AND Nasdaq/SPX ratio > 50-day SMA / Stop: Opposite volatility breakout or moving average cross (number not given) / Exit: Reversal of ROC condition or when indicator voting score drops below threshold (e.g., < 4/6) / Conditions: 4 out of 6 voting system confirmation; dual index relative strength ratio filters active / Data needed: Growth Index, Value Index, OEX, SPX, Nasdaq composite daily closing prices / Testable: yes / Claim: Robust trend systems generate ~15% CAGR but endure ~50% drawdowns / Clarity: high
- Rule: Volatility Breakout Counter-Trend Overlay Exit / Type: swing / Market: Index Futures / Timeframe: Daily / Entry: Existing long positional trade held (average hold 14-20 days) / Stop: N/A / Exit: Immediately liquidate long exposure if an adverse short-term volatility breakout triggers in the opposite direction (e.g., long liquidation shock) / Conditions: Used as an active risk-management exit overlay / Data needed: Intraday/Daily price and volatility breakout thresholds / Testable: yes / Claim: Protects trend following portfolios from severe momentum reversals and tail drawdowns / Clarity: medium

C. Forecasts to track
- None.

D. Your comment
Provides rigorous institutional macro-equity filters combining Growth/Value relative ROC with large-cap/tech market breadth ratios. The realistic warning that 15% CAGR trend models inherently carry 50% drawdowns is an essential reality check.

---

### Video 7: 2027 में कौन-से Mutual Funds देंगे दमदार रिटर्न? एक्सपर्ट्स से समझें! | Faydemand Fund Outlook 2027 | CNBC Awaaz. | cU1WrP8ftp8
Useful: YES
A. Key points
1. Core & Satellite Asset Allocation: Allocate 70% to 80% of total portfolio to Core funds (Multicap, Flexicap, and Nifty 100 Equal Weight Index Fund); allocate 20% to 30% to Satellite tactical momentum.
2. Precious metals (Gold/Silver) allocation rule: Maintain 10% to 15% (maximum 20% based on aggressive risk appetite) allocation; avoid over-allocating (30-50%) during parabolic peaks.
3. Debt asset allocation should be maintained with a 2 to 3-year investment horizon.
4. Macro valuation thesis: India nominal GDP growth runs at ~11%; after 2 consecutive years of equity underperformance, mean reversion catch-up occurs in Year 3.
5. Systematic Investment Plans (SIP) must never be paused during volatile drawdown phases.

B. Rules
- Rule: 80/20 Core-Satellite Mutual Fund Framework / Type: investing / Market: Indian Mutual Funds / Timeframe: Positional (3+ years) / Entry: Allocate 70-80% into Core funds (HDFC Nifty 100 Equal Weight, Multicap, Flexicap) and 10-20% into Gold/Debt / Stop: number not given / Exit: Periodic portfolio rebalancing back to initial allocation bands / Conditions: Do not exceed 20% in Gold/Silver; hold debt for 2-3 years; never pause SIPs in market corrections / Data needed: Fund NAVs, asset class percentage weights / Testable: yes / Claim: Multicap funds deliver 19-20% returns; equities catch up after 2 years of sub-GDP performance / Clarity: medium

C. Forecasts to track
- Macro Equity Catch-up Forecast: With nominal GDP growing at ~11% and equity consolidating for 2 years, Indian equity markets are due for a sharp multi-year catch-up rally heading into 2027 (stated by panellists on CNBC Awaaz).

D. Your comment
Standard conservative personal wealth allocation framework. Emphasizes equal-weight large-cap index funds over market-cap weighted equivalents to limit top-heavy stock concentration.

---

### Video 8: ATR Indicator Trading Strategy | Find Breakouts, Stop Loss & Position Size | Dhan ⚡ | hogk6_GmRKE
Useful: YES
A. Key points
1. ATR(14) cycle pattern: When 14-period ATR reaches its historical swing lows on the chart and flattens out, volatility compression signals an imminent breakout or breakdown.
2. Setup requires three aligned conditions: (a) ATR at historical lows and moving sideways, (b) clear consolidation range with defined support and resistance (e.g., 415 support, 445 resistance), and (c) breakout candle closing outside the range as a high-momentum long-bodied candle with high volume.
3. Entry execution options: Enter immediately at the close of the high-momentum breakout candle, or wait for a pullback to the broken resistance/support level.
4. Stop Loss rules: (a) Technical SL below previous swing low (e.g., 430 on a 445 breakout, approx 3% to 7%), (b) fixed risk limit of 2% to 3%, or (c) 1x to multiple ATR value below entry.
5. Profit target: Minimum Risk-to-Reward ratio of 1:2 (e.g., if risking 5 points, target 10 points; risking 15 points, target 30 points).

B. Rules
- Rule: ATR Volatility Compression Range Breakout / Type: swing / Market: Equities / Futures / Timeframe: 15-minute, 30-minute, or Daily / Entry: Buy when price closes above resistance with a long green high-momentum candle and high volume, following an ATR(14) sideways consolidation near multi-candle historical lows / Stop: Placed below recent swing low (3% to 7% risk), or 1x-2x ATR below entry / Exit: Set at fixed 1:2 Risk-Reward ratio (e.g., 10 points target for 5 points risk) / Conditions: 14-period ATR must be flat near historical lows; breakout candle must show expanding body size and elevated volume / Data needed: Candlestick price data, 14-period ATR, Volume / Testable: yes / Claim: Provides high-probability breakout trades by filtering for volatility expansion cycles / Clarity: high
- Rule: ATR Volatility Breakdown Short / Type: swing / Market: Equities / Futures / Timeframe: 15-minute, 30-minute, or Daily / Entry: Sell Short when price closes below support with a high-momentum bearish candle after ATR(14) compresses to historical range lows / Stop: Above recent swing high or 1x-2x ATR above entry / Exit: Fixed 1:2 Risk-Reward target / Conditions: ATR(14) near swing lows; large red candle closing below support with volume / Data needed: Candlestick OHLCV, 14-period ATR / Testable: yes / Claim: Captures downside momentum from compressed volatility zones / Clarity: high

C. Forecasts to track
- None.

D. Your comment
A practical, clean integration of ATR volatility compression with classic horizontal support/resistance breaks. Clear mechanical stop-loss (swing low or ATR multiple) and 1:2 target parameters make it fully backtestable.

---

### Video 9: Macro Market Analysis | NIFTY Options Trading Complete Course | Learn Like a Pro | Ganesh Sharma | n1UBs1gNx9Y
Useful: YES
A. Key points
1. Complete 12-factor quantitative pre-market scoring checklist evaluated every morning before 09:15 AM IST to determine daily directional bias.
2. Global equity indices check: S&P 500, Nasdaq, Nikkei, and Kospi. Categorize moves as small (< 0.5%) or large (> 1.0%). (e.g., Nasdaq -1.47%, Kospi -6.5%, Nikkei -5% indicates severe bearish open).
3. Gift Nifty gap calculation: Compare Gift Nifty trading level against previous day Nifty 50 cash close (e.g., Nifty close 25,100 vs Gift Nifty 24,930 = 170-point gap down).
4. India VIX filter: High volatility or intraday spike > 3% favors option selling strategies due to elevated premiums and anticipated mean reversion.
5. Macro & Institutional flow filters: Check INR currency strength, Crude oil (> 2% increase is negative for Indian equities), 91-day Indian Treasury bill yield / bond yield changes, and net FII / DII cash market flows.
6. Execution decision matrix: Sum the 12 indicators into Bullish, Bearish, and Neutral percentages. Only take aggressive directional trades when the dominant bias exceeds 65-70% (e.g., 70% Bullish, 10% Bearish, 20% Neutral). Avoid directional trades when gap between bullish and bearish is narrow (e.g., 50% vs 33%).

B. Rules
- Rule: 12-Factor Macro Checklist Directional Option Filter / Type: intraday / Market: Nifty 50 Options / Timeframe: Pre-market (daily before open) / Entry: Deploy directional option buying or credit spreads only when Morning Checklist yields >= 65% Bullish or >= 65% Bearish aggregate score across the 12 macro metrics / Stop: number not given / Exit: End of trading day or intraday target / Conditions: 12 factors evaluated: US indices (>1% move), Asian indices (Nikkei/Kospi), Gift Nifty spread, India VIX (% change > 3%), Crude Oil (>2% change), USDINR, 91-day T-bill yields, FII/DII cash flows, Sectoral indices / Data needed: Pre-market global quotes, Gift Nifty, India VIX, Brent Crude, USDINR, FII/DII net flows / Testable: yes / Claim: Filters emotional news trading and gives high-probability statistical market edge / Clarity: high
- Rule: High India VIX Option Selling Protocol / Type: options / Market: Nifty Options / Timeframe: Intraday / Positional / Entry: Sell premium (strangles/straddles/credit spreads) when India VIX spikes sharply by >= 3% in a single session / Stop: number not given / Exit: Volatility mean-reversion collapse / Conditions: VIX expanding rapidly into high absolute levels / Data needed: India VIX tick / daily data / Testable: partly / Claim: Option premiums become overpriced during sharp VIX expansions, yielding high edge on IV contraction / Clarity: medium

C. Forecasts to track
- None.

D. Your comment
Provides an objective 12-parameter pre-market scoring sheet requiring a >65% majority threshold before executing directional intraday option trades. Precise macro thresholds (>1% index moves, >2% crude moves, >3% VIX changes).

---

### Video 10: How to Backtest a Trading Strategy With Claude AI (3 Checks Before You Trust It) | sanya | njmOpdgSgn4
Useful: YES
A. Key points
1. London Breakout Setup: Mark the high and low range of the 1 hour immediately preceding the London open on a 5-minute EUR/USD chart.
2. Entry rule: If price breaks above the 1-hour box, buy at the close of the breakout candle. If price breaks below the box, sell at the close of the breakdown candle.
3. Target & Stop: Take Profit is set to exactly double the risk (1:2 Risk-Reward ratio). Stop loss is placed at 5 to 30 pips depending on the box range. Limit to 1 trade per day.
4. Robust backtesting sanity checks: Test in-sample on 2021-2024 data and preserve 2025-2026 strictly as an out-of-sample unseen test set.
5. Beware of lookahead bias in algorithmic backtesting: Entering at the open of the breakout candle (before the bar completes) creates inflated results; execution must strictly be registered at the bar's close.
6. Claimed performance metrics: Standard naive run had 1,275 trades, 35.7% win rate, +90R. Fixed rule-based run with proper close execution and 1-pip slippage/commission cost delivered 546 trades, 43% win rate, +130R total net return.

B. Rules
- Rule: Pre-London 1-Hour Box Breakout / Type: intraday / Market: Forex (EUR/USD) / Timeframe: 5-minute / Entry: Buy at the close of the 5-min candle that breaks above the 1-hour pre-London open high; Sell short at the close of the 5-min candle breaking below the 1-hour pre-London low / Stop: Opposite boundary of breakout candle or fixed 5-30 pips (risk R) / Exit: Take profit at exactly 2R (1:2 Risk-Reward); max 1 trade per day / Conditions: Trade only during London session open; breakout confirmed strictly on candle close; account for 1-pip transaction costs / Data needed: 1-minute or 5-minute EUR/USD historical bid/ask data / Testable: yes / Claim: Delivered 546 trades, 43% win rate, +130R profit net of 1-pip cost across out-of-sample data / Clarity: high

C. Forecasts to track
- None.

D. Your comment
A clearly defined, fully quantifiable breakout strategy with verified bar-close execution logic. The rigorous emphasis on out-of-sample validation (2021-2024 in-sample vs 2025-2026 test) and factoring in 1-pip friction makes it an exemplary algorithmic blueprint.

---

### Video 11: Nifty Report For Tomorrow and Banknifty News For 28 December Monday Market Analysis | FinoShares - Aarush Analysis | oK4BjT0Qr1o
Useful: YES
A. Key points
1. Gift Nifty key reversal support level identified at 25,290; holding above it drove a 150-point bounce into the weekend close.
2. Nifty key resistance for Monday session at 25,430; immediate critical support at 25,220. Expecting a gap-up opening targeting 25,430.
3. Bank Nifty key resistance identified at 63,295; strong multi-touch support established at 62,760.
4. Sensex resistance pegged at 82,525; primary immediate support pegged at 81,195.

B. Rules
- Rule: Nifty Intraday Key Level S/R Breakout / Type: intraday / Market: Nifty 50 Cash/Futures / Timeframe: Intraday (5m/15m) / Entry: Buy on breakout above 25,430 with target extension, or buy on confirmed pullback bounce off 25,220 support / Stop: Below support / resistance breach level (number not given) / Exit: Next key technical level (25,430 on longs) / Conditions: Confirm via Gift Nifty premium / Data needed: Nifty 50 spot / futures tick data / Testable: partly / Claim: 25,290 on Gift Nifty and 62,760 on Bank Nifty act as reliable high-conviction reversal zones / Clarity: medium

C. Forecasts to track
- Market Open Forecast for Monday (29 Dec 2026 session): Nifty to open gap-up and attempt to test the 25,430 resistance level; Bank Nifty expected to hold above 62,760 support and target 63,295.

D. Your comment
Standard pre-market discretionary technical levels for the upcoming trading session. Useful for day traders mapping out pivot zones, though specific entry trigger mechanics and stop-loss widths are omitted.

---

### Video 12: Nifty Stress Free Option Selling Strategy | Adjust Only Once | Best for Volatile Markets | Option Seekho Academy | raSibH7cvN0
Useful: YES
A. Key points
1. Execution day: Enter on the weekly expiry day (e.g., Thursday).
2. Weekly Leg Construction: Skip the immediate next weekly expiry and select the following weekly expiry (i.e., D+14 days out). Sell 4 lots of 600-point OTM Call, buy 1 lot of 500-point OTM Call; sell 4 lots of 600-point OTM Put, buy 1 lot of 500-point OTM Put.
3. Monthly Leg Construction: In the current month's monthly expiry, buy 1 lot ATM Call and 1 lot ATM Put; sell 1 lot of 500-point OTM Call and 1 lot of 500-point OTM Put.
4. Stop Loss rule: Exit the entire combined portfolio if the net trade loss reaches 4% of allocated capital at any time.
5. Adjustment Rule: Wait until 1 day prior to the selected weekly expiry (e.g., Wednesday). Close 3 out of the 4 lots of the 600-point OTM Call and Put shorts that were sold in step 2, leaving the residual position heavily hedged and immune to tail moves.

B. Rules
- Rule: Multi-Expiry Nifty Asymmetric Calendar Condor / Type: options / Market: Nifty 50 Options / Timeframe: Positional (holding ~13 days) / Entry: On weekly expiry day: (1) In Exp+2 weeks, Sell 4 lots 600-pt OTM CE, Buy 1 lot 500-pt OTM CE; Sell 4 lots 600-pt OTM PE, Buy 1 lot 500-pt OTM PE. (2) In Monthly Exp, Buy 1 lot ATM CE & PE; Sell 1 lot 500-pt OTM CE & PE / Stop: Exit entire position immediately if total strategy MTM loss breaches 4% / Exit: 1 day before the weekly expiry (Wednesday), square off 3 lots of the 4 short 600-pt OTM CE & PE legs; close remaining position on expiry day / Conditions: Executed strictly on weekly expiry day; adjustment triggered mechanically exactly 1 day before second weekly expiry / Data needed: Nifty multi-expiry option chain pricing / Testable: yes / Claim: Withstands large volatile swings with only one scheduled adjustment and low stress / Clarity: high

C. Forecasts to track
- None.

D. Your comment
A highly detailed, fully rule-based asymmetric calendar ratio spread. The scheduled mechanical reduction of 3 naked short lots one day prior to expiry dramatically compresses tail gamma risk, backed by a strict 4% capital stop-loss.

---

### Top 10 Most Promising Rules Across All Videos
1. **Pre-London 1-Hour Box Breakout (Video 10)**: Clear, objective breakout rules with verified 1:2 RR, bar-close execution, and proven +130R backtest net of costs.
2. **Multi-Expiry Nifty Asymmetric Calendar Condor (Video 12)**: Exceptional mechanical options structure using multi-expiry calendar hedging with a single timed adjustment and strict 4% total portfolio stop loss.
3. **ATR Volatility Compression Range Breakout (Video 8)**: Combines multi-period ATR cyclical compression lows with confirmed horizontal price range breaks and defined 1:2 RR targets.
4. **12-Factor Macro Checklist Directional Filter (Video 9)**: Imposes a quantifiable >=65% confluence threshold across global equities, bond yields, crude, and VIX before executing directional index option trades.
5. **Nelson Freeburg Growth vs Value Relative Strength Engine (Video 6)**: Rigorous dual-ratio breadth filter (OEX/SPX and Nasdaq/SPX above 50-day SMA) confirming 2-bar Growth ROC dominance.
6. **High India VIX Option Selling Protocol (Video 9)**: Exploits volatility premium overpricing by initiating options credit structures specifically during sharp >=3% single-day VIX spikes.
7. **Volatility Breakout Counter-Trend Overlay Exit (Video 6)**: Institutional money management overlay that forcefully cuts long exposure during sudden adverse volatility expansions to curtail drawdowns.
8. **100-MA Open Interest Surge Breakout (Video 5)**: Uses a 100-period moving average directly on intraday Change in OI to identify explosive institutional volume commitments.
9. **80/20 Core-Satellite Mutual Fund Framework (Video 7)**: Provides disciplined portfolio risk management by capping high-beta and precious metal allocations to 10-20% and preserving systematic investing during corrections.
10. **Avoid K-Fold Cross Validation in Financial Time-Series (Video 1)**: Essential quant model testing principle preventing severe lookahead and data-mining bias in algorithmic strategy validation.

---

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-27_02,0syNgsd635M,"082: Machine Learning With Kris Longmore [AUDIO ONLY]",Avoid K-Fold Cross Validation in Financial Time-Series,other,Any,Any,"N/A","N/A","N/A","When validating ML models on financial time-series, do not use standard shuffled K-fold cross-validation; use purged, combinatorial, or sequential walk-forward splits",Historical price series,yes,"Standard K-fold introduces lookahead bias and produces false out-of-sample performance",high
Packet_2026-12-27_02,FD1kj-aIEeE,"Three Qualities of Successful Stock Investor | Lesson from One Up on Wall Street by Peter Lynch",Peter Lynch Long-Term Capital Allocation Filter,investing,Equities,"3 to 5 years","Buy shares of fundamentally strong, growing companies during drawdowns/normal times","Company insolvency / bankruptcy risk or fundamental deterioration (no mechanical stop)","Hold for at least 3 to 5 years through market recessions; exit if business fails","Capital deployed must be surplus money not required for living expenses for at least several years","Fundamental balance sheet solvency, revenue/earnings growth",partly,"Peter Lynch delivered ~29.2% annualized return over his fund management career",medium
Packet_2026-12-27_02,ZAcB9F-Mc_Y,"Open Interest Indicator Explained | OI, Change in OI & Multi OI",100-MA Open Interest Surge Breakout,intraday,Index Futures,"5-minute or 1-hour","Enter directional breakout when price breaks support/resistance while Change in OI sharply surges above its 100-period MA","number not given","number not given","Sharp expansion in Change in OI plotted with 100-period Moving Average on futures","Index Futures 5m/1h intraday data with OI and Change in OI",partly,"Sharp surge in Change in OI signals a high-probability explosive move",medium
Packet_2026-12-27_02,_Q8_ApqWvU0,"050: The work of Nelson Freeburg and what we can learn about model development. [AUDIO ONLY]",Nelson Freeburg Growth vs Value Relative Strength Engine,positional,US Equities,Daily,"Buy Long when Growth ROC crosses and closes above Value ROC for 2 consecutive bars, PROVIDED OEX/SPX ratio > 50-day SMA AND Nasdaq/SPX ratio > 50-day SMA","Opposite volatility breakout or moving average cross (number not given)","Reversal of ROC condition or when indicator voting score drops below threshold (< 4/6)","4 out of 6 voting system confirmation; dual index relative strength ratio filters active","Growth Index, Value Index, OEX, SPX, Nasdaq composite daily closing prices",yes,"Robust trend systems generate ~15% CAGR but endure ~50% drawdowns",high
Packet_2026-12-27_02,_Q8_ApqWvU0,"050: The work of Nelson Freeburg and what we can learn about model development. [AUDIO ONLY]",Volatility Breakout Counter-Trend Overlay Exit,swing,Index Futures,Daily,"Existing long positional trade held (average hold 14-20 days)","N/A","Immediately liquidate long exposure if an adverse short-term volatility breakout triggers in the opposite direction","Used as an active risk-management exit overlay","Intraday/Daily price and volatility breakout thresholds",yes,"Protects trend following portfolios from severe momentum reversals and tail drawdowns",medium
Packet_2026-12-27_02,cU1WrP8ftp8,"2027 में कौन-से Mutual Funds देंगे दमदार रिटर्न? एक्सपर्ट्स से समझें! | Faydemand Fund Outlook 2027",80/20 Core-Satellite Mutual Fund Framework,investing,Indian Mutual Funds,Positional,"Allocate 70-80% into Core funds (HDFC Nifty 100 Equal Weight, Multicap, Flexicap) and 10-20% into Gold/Debt","number not given","Periodic portfolio rebalancing back to initial allocation bands","Do not exceed 20% in Gold/Silver; hold debt for 2-3 years; never pause SIPs in market corrections","Fund NAVs, asset class percentage weights",yes,"Multicap funds deliver 19-20% returns; equities catch up after 2 years of sub-GDP performance",medium
Packet_2026-12-27_02,hogk6_GmRKE,"ATR Indicator Trading Strategy | Find Breakouts, Stop Loss & Position Size",ATR Volatility Compression Range Breakout,swing,Equities / Futures,"15-minute, 30-minute, or Daily","Buy when price closes above resistance with a long green high-momentum candle and high volume, following an ATR(14) sideways consolidation near multi-candle historical lows","Placed below recent swing low (3% to 7% risk), or 1x-2x ATR below entry","Set at fixed 1:2 Risk-Reward ratio (e.g., 10 points target for 5 points risk)","14-period ATR must be flat near historical lows; breakout candle must show expanding body size and elevated volume","Candlestick price data, 14-period ATR, Volume",yes,"Provides high-probability breakout trades by filtering for volatility expansion cycles",high
Packet_2026-12-27_02,hogk6_GmRKE,"ATR Indicator Trading Strategy | Find Breakouts, Stop Loss & Position Size",ATR Volatility Breakdown Short,swing,Equities / Futures,"15-minute, 30-minute, or Daily","Sell Short when price closes below support with a high-momentum bearish candle after ATR(14) compresses to historical range lows","Above recent swing high or 1x-2x ATR above entry","Fixed 1:2 Risk-Reward target","ATR(14) near swing lows; large red candle closing below support with volume","Candlestick OHLCV, 14-period ATR",yes,"Captures downside momentum from compressed volatility zones",high
Packet_2026-12-27_02,n1UBs1gNx9Y,"Macro Market Analysis | NIFTY Options Trading Complete Course | Learn Like a Pro",12-Factor Macro Checklist Directional Option Filter,intraday,Nifty 50 Options,Pre-market,"Deploy directional option buying or credit spreads only when Morning Checklist yields >= 65% Bullish or >= 65% Bearish aggregate score across the 12 macro metrics","number not given","End of trading day or intraday target","12 factors evaluated: US indices (>1% move), Asian indices, Gift Nifty spread, India VIX (>3%), Crude Oil (>2%), USDINR, 91-day T-bills, FII/DII cash flows, Sectoral indices","Pre-market global quotes, Gift Nifty, India VIX, Brent Crude, USDINR, FII/DII net flows",yes,"Filters emotional news trading and gives high-probability statistical market edge",high
Packet_2026-12-27_02,n1UBs1gNx9Y,"Macro Market Analysis | NIFTY Options Trading Complete Course | Learn Like a Pro",High India VIX Option Selling Protocol,options,Nifty Options,Intraday / Positional,"Sell premium (strangles/straddles/credit spreads) when India VIX spikes sharply by >= 3% in a single session","number not given","Volatility mean-reversion collapse","VIX expanding rapidly into high absolute levels","India VIX tick / daily data",partly,"Option premiums become overpriced during sharp VIX expansions, yielding high edge on IV contraction",medium
Packet_2026-12-27_02,njmOpdgSgn4,"How to Backtest a Trading Strategy With Claude AI (3 Checks Before You Trust It)",Pre-London 1-Hour Box Breakout,intraday,Forex (EUR/USD),5-minute,"Buy at close of 5-min candle breaking above 1-hour pre-London open high; Sell short at close of 5-min candle breaking below 1-hour pre-London low","Opposite boundary of breakout candle or fixed 5-30 pips (risk R)","Take profit at exactly 2R (1:2 Risk-Reward); max 1 trade per day","Trade only during London session open; breakout confirmed strictly on candle close; account for 1-pip transaction costs","1-minute or 5-minute EUR/USD historical bid/ask data",yes,"Delivered 546 trades, 43% win rate, +130R profit net of 1-pip cost across out-of-sample data",high
Packet_2026-12-27_02,oK4BjT0Qr1o,"Nifty Report For Tomorrow and Banknifty News For 28 December Monday Market Analysis",Nifty Intraday Key Level S/R Breakout,intraday,Nifty 50 Cash/Futures,Intraday,"Buy on breakout above 25,430 with target extension, or buy on confirmed pullback bounce off 25,220 support","Below support / resistance breach level (number not given)","Next key technical level (25,430 on longs)","Confirm via Gift Nifty premium","Nifty 50 spot / futures tick data",partly,"25,290 on Gift Nifty and 62,760 on Bank Nifty act as reliable high-conviction reversal zones",medium
Packet_2026-12-27_02,raSibH7cvN0,"Nifty Stress Free Option Selling Strategy | Adjust Only Once | Best for Volatile Markets",Multi-Expiry Nifty Asymmetric Calendar Condor,options,Nifty 50 Options,Positional,"On weekly expiry day: (1) In Exp+2 weeks, Sell 4 lots 600-pt OTM CE, Buy 1 lot 500-pt OTM CE; Sell 4 lots 600-pt OTM PE, Buy 1 lot 500-pt OTM PE. (2) In Monthly Exp, Buy 1 lot ATM CE & PE; Sell 1 lot 500-pt OTM CE & PE","Exit entire position immediately if total strategy MTM loss breaches 4%","1 day before the weekly expiry (Wednesday), square off 3 lots of the 4 short 600-pt OTM CE & PE legs; close remaining position on expiry day","Executed strictly on weekly expiry day; adjustment triggered mechanically exactly 1 day before second weekly expiry","Nifty multi-expiry option chain pricing",yes,"Withstands large volatile swings with only one scheduled adjustment and low stress",high
```

ALL VIDEOS DONE: 12
