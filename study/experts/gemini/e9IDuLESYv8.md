# A Simple VWAP Rule Beats Buy & Hold | Full Backtest In Python
स्रोत: transcript: CodeTrading · https://www.youtube.com/watch?v=e9IDuLESYv8 · Gemini ने पढ़ा 2026-12-20 21:50 UTC

## Point-by-point
- Strategy uses 15-minute timeframe intraday charts with VWAP and Day Open price comparison.
- Long Entry conditions: Close > VWAP AND Close > Day Open Price (candle color condition optional/tested both ways, omitting candle color yielded higher returns in backtest).
- Short Entry conditions: Close < VWAP AND Close < Day Open Price.
- Stop-Loss: Trailing stop loss calculated as 1.5 times the Average True Range (ATR). Optimized tested between 0.5 to 2.5 with 1.5 giving robust returns.
- Exit rule: Mandatory square-off/close all open positions at the end of the day session (set at 15:45 in code example).
- Backtest results show sensitivity to transaction commissions on lower timeframes (15-min), wiping out gains at 0.1% commission, highlighting the need for low-brokerage/discount brokers for intraday algorithmic execution.

## Niyam
- [new/yes] Intraday VWAP and Day Open Breakout Long: Enter long on 15-min timeframe if close price is above VWAP and above the current day's open price, exiting via ATR trailing stop or at day end. | entry: Close > VWAP and Close > Day Open | exit: ATR Trailing Stop or End of Day session close | stop: 1.5 * ATR trailing stop-loss
- [new/yes] Intraday VWAP and Day Open Breakdown Short: Enter short on 15-min timeframe if close price is below VWAP and below the current day's open price, exiting via ATR trailing stop or at day end. | entry: Close < VWAP and Close < Day Open | exit: ATR Trailing Stop or End of Day session close | stop: 1.5 * ATR trailing stop-loss
