# I Backtested the Connors RSI2 Strategy On The S&P500: Here Is What Happened
स्रोत: transcript: Daytrading Ideas · https://www.youtube.com/watch?v=sWh2rJCGLLw · Gemini ने पढ़ा 2026-12-21 13:49 UTC

## Point-by-point
- Connors RSI-2 long entry: Buy when the 2-period RSI closes below 10 on a daily chart.
- Connors RSI-2 short entry: Sell short when the 2-period RSI closes above 90 on a daily chart.
- Connors RSI-2 trend filter: Only take long trades when the daily price is above the 200-day simple moving average (SMA), and short trades when below it.
- Connors RSI-2 refinement: Restrict long entries further by requiring 2-period RSI to be under 5, and short entries over 95 (tested but found to reduce total return).
- Connors RSI-2 exit rule: Hold the trade with no stop-loss until the daily price closes back past the 5-day simple moving average.
- Strategy comparison finding: Buy-and-hold outperformed the active Connors RSI-2 strategy over long-term multi-year periods on S&P 500.
- Tested modifications that failed to improve results: Adding ADX trend strength filter, requiring the 200 DMA itself to be rising/falling, using weekly candles, and adding a 2.5 ATR stop loss.

## Niyam
- [known/yes] Connors RSI-2 Long Setup: Buy on daily chart when 2-period RSI closes below 10 while price is above 200 DMA, exiting when price closes back past 5-day SMA with no stop-loss | entry: Close of candle when 2-period RSI < 10 and Price > 200 DMA | exit: Close back past 5-day SMA | stop: No stop loss used in base strategy
- [known/yes] Connors RSI-2 Short Setup: Sell short on daily chart when 2-period RSI closes above 90 while price is below 200 DMA, exiting when price closes back past 5-day SMA with no stop-loss | entry: Close of candle when 2-period RSI > 90 and Price < 200 DMA | exit: Close back past 5-day SMA | stop: No stop loss used in base strategy
