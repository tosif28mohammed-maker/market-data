# A Viewer Built a Day Trading Strategy I Couldn't Break
स्रोत: transcript: Algovibes [local qwen2.5:7b] · https://www.youtube.com/watch?v=vP9YNnrftiA · Gemini ने पढ़ा 2026-12-21 13:49 UTC

## Point-by-point
- Video mentions that the strategy is for intraday trading on NASDAQ, using 5-minute candles.
- The strategy involves a breakout setup where the price must be above the moving average and above the previous 8 candles' high.
- The strategy trades only when the price action resembles a person walking 20 steps but only 2 meters forward, indicating a low efficiency ratio.
- Noise bands are used to check if the price is within the range of the last 14 days. If it is, it's considered noise and no action is taken.
- The trading session is from 9:40 AM to 3:00 PM New York time. For short trades, the opposite conditions apply.
- Entry is when the price breaks above the moving average and the previous 8 candles' high.
- Stop-loss is set at 2x the average candle range, and trailing stop is set 3.5x the average range behind the high point.
- Exit is at 3:55 PM, 5 minutes before the market closes, and no overnight positions are held.
- The strategy uses a backtest from 2020 to 2025, resulting in 940 trades and +154 R.
- The strategy uses a backtest from 2026, resulting in an additional +33 R.
- The strategy has a profit factor of 1.4, with an average random version yielding +60 R.
- The best version of the strategy yielded +131 R, while the strategy itself yielded +197 R.
- The settings were tested with 243 combinations, all yielding +243 R.
- The strategy performed poorly on the S&P 500 and Russell 2000 indices.

## Niyam
- [known/yes] Intraday trading on NASDAQ using 5-minute candles. Setup: price above 200 DMA and above the previous 8 candles' high. Entry: price breaks above the moving average and the previous 8 candles' high. Stop-loss: 2x the average candle range. Trailing stop: 3.5x the average range behind the high point. Exit: 3:55 PM, 5 minutes before the market closes. | entry: price breaks above the moving average and the previous 8 candles' high | exit: 3:55 PM, 5 minutes before the market closes | stop: 2x the average candle range
