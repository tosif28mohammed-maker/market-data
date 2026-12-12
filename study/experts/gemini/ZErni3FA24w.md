# 3 Bollinger Band Trading Strategies
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=ZErni3FA24w · Gemini ने पढ़ा 2026-12-12 11:07 UTC

## Point-by-point
- Bollinger Bands consist of a middle band (simple moving average, e.g., 10-day) and upper/lower bands set at a number of standard deviations (typically 2) away from the mean.
- Strategy 1 (Mean Reversion - Simple): Go long when the share price closes 2 standard deviations below the 10-day average. Exit when it crosses above the 10-day average. Tested on S&P 500; results showed sharp drops and poor equity curves making it untradable.
- Strategy 2 (Bollinger Band Squeeze): Monitoring when bands get tighter indicating shrinking volatility; backtests across various assets (like PepsiCo) showed mediocre returns compared to Buy and Hold.
- Strategy 3 (Trend Following / Breakout): Buy a breakout from the upper band and stay in the trade until price breaks below the lower band. Backtested on S&P 500 from 1960 (81 trades), resulting in 4% annual returns and 26% maximum drawdown while invested 56% of the time.
- Strategy 4 (Optimized Mean Reversion): Use a 5-day moving average with bands set to 1.5 standard deviations. Buy when S&P 500 closes below the lower band. Exit on a day with strength when the close ends higher than yesterday's high. Backtested since 1993: 9% annual return, 500 trades, 76% win rate, average gain 0.5% per trade over 5 holding days, invested 25% of the time.

## Niyam
- [known/yes] Bollinger Band Simple Mean Reversion: Buy when price closes 2 standard deviations below the 10-day SMA, exit when price crosses above the 10-day SMA | entry: Close < (10-day SMA - 2 * Standard Deviation) | exit: Close crosses above 10-day SMA | stop: not specified
- [known/yes] Bollinger Band Trend Following Breakout: Buy when price breaks out above the upper Bollinger Band, exit when price breaks below the lower Bollinger Band | entry: Price breaks above upper Bollinger Band | exit: Price breaks below lower Bollinger Band | stop: not specified
- [new/yes] Optimized Bollinger Band Mean Reversion: Buy when price closes below the lower band of a 5-day SMA with 1.5 standard deviations, exit when today's close is higher than yesterday's high | entry: Close < (5-day SMA - 1.5 * Standard Deviation) | exit: Today's close > Yesterday's high | stop: not specified
