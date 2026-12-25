# Opening Range Breakout Strategy with ATR Filter
स्रोत: transcript: Trading Steady · https://www.youtube.com/watch?v=1Lq9OUAdGKs · Gemini ने पढ़ा 2026-12-25 15:54 UTC

## Point-by-point
- Opening Range Setup: Use 15-minute chart, identify the 9:30 candle (New York opening time set in TradingView).
- Range Definition: Take the high and low of the 9:30 candle to define the opening range for the day.
- Entry Condition: Wait for a 15-minute candle to break outside and close above (for long) the opening range. Enter immediately at the open of the next candle.
- Stop Loss: Place the stop loss at the bottom of the opening range.
- Take Profit: Aim for a 1.5 to 1 take profit ratio relative to the risk.
- ATR Filter Setup: Use Average True Range (ATR) with a length of 1,344 (calculated as 4 candles/hour * 24 hours/day * 14 days lookback) to measure recent volatility.
- Maximum Opening Range Filter: Set the maximum acceptable opening range size to 3 times the 1,344-period ATR value at the 9:30 candle. Skip trades where the 9:30 candle size exceeds 3x ATR.
- Minimum Opening Range Filter: Set the minimum acceptable opening range size to 1.25 times the 1,344-period ATR value. Skip trades where the opening range is smaller than 1.25x ATR.

## Niyam
- [new/yes] Trade 15-min Opening Range Breakout of the 9:30 candle with ATR filters (Min: 1.25x ATR, Max: 3x ATR) using a 1.5:1 reward-to-risk ratio | entry: Open of the next candle after a 15-minute candle closes outside (above/below) the 9:30 candle range | exit: 1.5 to 1 take profit ratio | stop: Opposite end (bottom/top) of the 9:30 opening range
