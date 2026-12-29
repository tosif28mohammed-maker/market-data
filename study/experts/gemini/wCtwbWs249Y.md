# Larry Connors RSI(2) Pullback Strategy Tested
स्रोत: transcript: Backtest or Bust · https://www.youtube.com/watch?v=wCtwbWs249Y · Gemini ने पढ़ा 2026-12-28 23:29 UTC

## Point-by-point
- Larry Connors RSI(2) mean reversion strategy tested on SPY and QQQ using daily bars.
- Trend filter requires the daily close to be above the 200-day simple moving average.
- Entry trigger is a 2-day RSI closing below 10, executing a market-on-close order on that day.
- Exit rule is at the close of the first subsequent day that closes above the 5-day moving average.
- No stop-loss is used in the published rule, relying on the 200 DMA trend filter to avoid bear markets.
- The system generates approximately 10 trades per year, sitting in cash between trades.
- A 4-hour SPY variant showed a profit factor of 3.26 with a max drawdown of 2.8%, though treated as a variant requiring forward testing.

## Niyam
- [known/yes] Buy SPY or QQQ at daily close when close is above 200 SMA and 2-day RSI is below 10, exit when close is above 5-day MA | entry: Buy at daily close when 2-day RSI < 10 and Close > 200 DMA | exit: Exit at the close of the first later day that closes above the 5-day moving average | stop: number nahi diya
