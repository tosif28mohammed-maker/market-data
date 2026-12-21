# Does the RSI 2 Pullback Work? 1,713 Backtests, 10 Years
स्रोत: transcript: Algo Trading Bots Lab · https://www.youtube.com/watch?v=dxny0Twpg8Q · Gemini ने पढ़ा 2026-12-21 13:49 UTC

## Point-by-point
- RSI-2 pullback strategy uses a 2-period RSI for extreme levels combined with a 200-period moving average for trend filter.
- Buy rule: Price is above the 200-period average and 2-period RSI falls below 10, entering long at the next open.
- Sell rule (short): Price is below the 200-period average and 2-period RSI rises above 90, entering short at the next open.
- Exit rule (moving average cross): Exit when price closes back through a 5-period moving average.
- Stop-loss rule: Fixed stop-loss placed 3 ATR (Average True Range) away from the entry price.
- Alternative exit tested: Take profit of 1, 2, or 3 ATR, trailing stop, or a time limit.
- Trend strength filter: Optional filter requiring ADX to be above 25 for trend confirmation before taking trades.
- Position sizing: Risk 0.25% (a quarter of 1%) of total account balance per trade.
- Best performing variant found in backtests: Euro/Dollar 1-hour chart using RSI level 10, 100-period trend average, no moving average exit, and a fixed take profit of 3 ATR.

## Niyam
- [known/yes] RSI-2 Pullback Long Entry with 200 SMA Trend Filter | entry: Next candle open after signal | exit: When price closes back through the 5-period moving average | stop: 3 ATR from entry
- [known/yes] RSI-2 Pullback Short Entry with 200 SMA Trend Filter | entry: Next candle open after signal | exit: When price closes back through the 5-period moving average | stop: 3 ATR from entry
- [known/yes] ADX Trend Strength Filter for RSI-2 Pullback | entry: Execute trade only if ADX > 25 | exit: Standard strategy exit | stop: 3 ATR
