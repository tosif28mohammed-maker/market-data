# I Tested RSI-2 on 500 Stocks Over 10 Years — Complete Results
स्रोत: transcript: Backtest Everything · https://www.youtube.com/watch?v=QEAlK2qQrdQ · Gemini ने पढ़ा 2026-12-29 16:41 UTC

## Point-by-point
- RSI-2 strategy uses a 2-period RSI instead of the standard 14-period RSI for mean reversion.
- Buy signal is triggered when the 2-period RSI drops below 10 (extremely oversold condition).
- Sell signal is triggered when the 2-period RSI rises above 90 (extremely overbought condition) or after a fixed holding period of 5 days.
- The backtest was conducted across 500 liquid stocks/symbols with 10 years of daily data, standard commission, and slippage assumptions.
- Overall performance showed 84% of tested symbols were profitable, with a 62.5% average win rate and an average profit factor of 1.18.
- Top performing stocks in this strategy were high-volatility growth stocks and technology/semiconductor stocks (e.g., TSLA, AMD, NVDA, MU).
- The strategy failed significantly on stocks in persistent secular downtrends (e.g., LCID, MARA), where buying oversold dips acts as catching falling knives.
- Sector-wise, tech dominated with 90% profitability, while biotech proved dangerous and prone to value traps.
- Optimization tests showed that standard 10/90 thresholds worked best, and adding a 200 SMA trend filter actually reduced overall returns by 12%.
- Recommended position sizing is a maximum of 10% per trade on daily charts, avoiding low liquidity stocks and earnings weeks.

## Niyam
- [new/yes] Execute a swing mean-reversion buy trade when the 2-period RSI crosses below 10 on daily charts for liquid tech and growth stocks. | entry: When 2-period RSI crosses below 10 | exit: When 2-period RSI crosses above 90 or after 5 holding days | stop: 10% stop loss (optional for risk management)
