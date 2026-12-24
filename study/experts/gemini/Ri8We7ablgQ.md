# The RSI(2) Strategy Passed Every Test. Why We Still Don't Trust It
स्रोत: transcript: RIP Backtest · https://www.youtube.com/watch?v=Ri8We7ablgQ · Gemini ने पढ़ा 2026-12-24 15:49 UTC

## Point-by-point
- Strategy uses a 2-day RSI indicator to identify short-term oversold conditions in an uptrend.
- Entry condition: SPY (S&P 500 ETF) must be trading above its 200-day moving average (long-term uptrend filter).
- Entry trigger: 2-day RSI must close below 10.
- Exit condition: Close the position at the first close above the 5-day moving average.
- The strategy does not use stop-losses or profit targets, relying on the 5-day moving average exit.
- Backtest results (1994-2026) showed 257 trades with a 76% win rate and an average profit of 0.62% per trade after costs.
- The strategy significantly reduced maximum drawdown (14.8%) compared to buy-and-hold (55.2%) but underperformed in total absolute returns over 32 years.
- Random dip-buying in an uptrend also yields positive results, suggesting the RSI(2) edge is partly due to the general market uptrend.
- The strategy showed performance degradation after its publication in 2008 (0.81% per trade before vs 0.48% after).
- Testing on other indices (QQQ, DAX) showed weaker performance, indicating the strategy is highly specific to the SPY/S&P 500 market structure.

## Niyam
- [known/yes] Buy SPY when it is above 200-day SMA and 2-day RSI closes below 10; exit at first close above 5-day SMA | entry: Close below 10 on 2-day RSI while price is above 200-day SMA | exit: First close above 5-day SMA | stop: None
