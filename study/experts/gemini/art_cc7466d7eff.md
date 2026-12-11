# Bank Nifty scales fresh record highs; Nifty tests 25,500 before closing near 25,400 (Zerodha Aftermarket Report)
स्रोत: transcript: Zerodha Aftermarket Report (article) · https://aftermarketreport.zerodha.com/p/bank-nifty-scales-fresh-record-highs · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- Daily market summary covers Nifty intraday volatility between 25,277 and 25,500 with major resistance observed near 25,500 and 200 DMA at 23,991.
- Fear & Greed Index reached 70 (greed territory) while market breadth diverged negatively (1,295 declining vs 1,080 advancing).
- Market health indicators: 57.8% of Nifty 500 stocks trade above their 50-DMA, while only 41.9% of NSE stocks trade above their 200-DMA, reflecting an uneven rally.
- Sector momentum observation: PSU Banks, Financial Services, and Banking sectors exhibited persistent relative outperformance over both 20-session and 60-session rolling windows, whereas IT underperformed Nifty 500 by 7.6% over 20 sessions.
- Derivatives sentiment: FII index futures long positioning dropped to 33.4% as FIIs net sold index futures contracts, while retail/HNI participants maintained a 60% net long posture.
- Strategy risk management threshold: Quant/algo trading systems should incorporate a strategy kill-switch rule when live trading drawdown reaches 2x of historical backtested maximum drawdown (2x MaxDD).
- Barbell tail-risk strategy: Allocating the core portfolio into safe/defensive assets while systematically allocating a small premium budget into deep out-of-the-money (OTM) Nifty put options to hedge against catastrophic crashes.

## Niyam
- [new/yes] Algorithmic Strategy Decommissioning / Stop Rule: Cease executing an algorithmic or systematic trading strategy when its real-time live drawdown reaches 2x of its historical backtested maximum drawdown (MaxDD). | entry: N/A (Strategy ongoing operation) | exit: Decommission/stop running the strategy immediately when current live drawdown exceeds 2 * backtested Max Drawdown | stop: Live portfolio drawdown = 2x backtest MaxDD
- [new/yes] Nifty Barbell Tail-Risk Hedging: Combine a conservative or core equity portfolio allocation with recurring purchases of deep out-of-the-money (OTM) Nifty put options for crash protection. | entry: Allocate the bulk of capital in safe portfolio assets, and continuously buy low-delta / deep OTM Nifty put options as catastrophic insurance | exit: Liquidate puts during major market crashes/drawdowns or let expire worthless as insurance cost | stop: Total premium paid for deep OTM puts (budgeted insurance cost)
- [twist/yes] Multi-Timeframe 20/60 Session Sector Relative Strength Filter: Allocate long positions only to sectors outperforming Nifty 500 across both 20-session and 60-session lookback periods, and short or avoid sectors underperforming the benchmark by >7% over 20 sessions. | entry: Buy sector leaders when Sector_Return_20d > Nifty500_Return_20d AND Sector_Return_60d > Nifty500_Return_60d | exit: Exit when 20-day sector relative return drops below benchmark | stop: Number nahi diya
