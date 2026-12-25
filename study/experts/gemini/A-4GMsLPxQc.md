# I Tested the Secret Quant Strategy That Made $50 Million on Wall Street
स्रोत: transcript: Unbiased Trading · https://www.youtube.com/watch?v=A-4GMsLPxQc · Gemini ने पढ़ा 2026-12-25 19:25 UTC

## Point-by-point
- Pairs trading strategy based on Yale researchers' 1998 paper 'Pairs Trading Performance of a Relative Value Arbitrage Rule'.
- Step 1: Normalization and Matching. Take each common stock and normalize each to start at exactly $1. Find its closest twin (the stock that tracked it most closely over the past 12 months formation period) to create pairs.
- Step 2: Trading. Monitor the spread of each pair. When two stocks diverge by more than 2 standard deviations (sigma) from each other, execute the trade.
- Entry mechanism: Short the winner and long the loser (each with $1 position size, or equal weighted legs).
- Exit mechanism: Close the trade when the price reverts back to the mean, or at the end of a 6-month rolling trading window.
- Market-neutral properties: Longs and shorts hedge out broad market movements, making correlation to the S&P 500 (SPY) near zero, though sector/stock specific risk remains.
- Execution speed warning: Automated execution is critical. A 1-day execution delay significantly degrades CAGR (e.g., drops from 7.3% to 1.8% for top 5 pairs), proving manual execution is non-viable.

## Niyam
- [known/yes] Pairs Trading Strategy: Normalize stock prices to $1 over a 12-month formation period to find closest twin pairs, then open positions when the pair's spread exceeds 2 standard deviations (2 sigma) by shorting the winner and longing the loser, exiting on mean reversion or after a 6-month rolling window. | entry: Short the outperforming stock and long the underperforming stock when their price spread exceeds 2 standard deviations (2 sigma). | exit: Close positions when prices revert to the mean or at the end of the 6-month trading window. | stop: None explicitly defined by fixed price; time-based exit at 6 months or mean reversion.
