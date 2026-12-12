# $284,520 Backtested NQ RSI Mean Reversion Trading Strategy
स्रोत: transcript: SoloQuantTrader · https://www.youtube.com/watch?v=dRrNRc_aUS4 · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- Larry Connors RSI 2 Strategy variant tested on NASDAQ Futures (NQ) over 16 years across 416 real trades.
- Entry condition: 2-period RSI crosses below 30 at close, enter long on the next open with a market order.
- Stop-loss: Set 2 Average True Range (ATR, 14-period) below the entry fill price. No profit target is used.
- Exit condition: Exit on the next open when the 2-period RSI crosses back above 70.
- Risk considerations: Stop-loss distance is dynamic based on ATR, meaning dollar risk expands during high volatility crashes.
- Potential strategy modifications to test: Fixed dollar risk or micro contracts when stop size is too large; Trend filter such as 200-day or 50-day moving average; Time-based exit or trailing stop to protect unrealized profits.

## Niyam
- [new/yes] Jab 2-period RSI 30 ke neeche close ho, toh agle open par long entry lein, stop-loss 2 ATR (14-period) neeche rakhein, aur exit tab karein jab RSI 70 ke upar cross karke agle open par bechein. | entry: Next open after 2-period RSI closes below 30 | exit: Next open after 2-period RSI crosses above 70 | stop: 2 Average True Range (14-period ATR) below entry fill price
