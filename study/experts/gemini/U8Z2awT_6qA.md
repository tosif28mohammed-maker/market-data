# How to quickly identify when an edge has gone by Better System Trader and Dave Bergstrom
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=U8Z2awT_6qA · Gemini ने पढ़ा 2026-12-20 15:58 UTC

## Point-by-point
- Dave Bergstrom suggests using an 'Edge Ratio' (e-ratio) to measure post-signal trading edge decay by calculating the normalized favorable price movement divided by the normalized adverse price movement post-signal.
- Calculate the e-ratio by measuring average normalized volatility favorable excursion divided by normalized volatility average adverse excursion from 1 to n bars after the signal occurs.
- If a strategy has positive backtest and out-of-sample results but has a negative or unfavorable e-ratio, discard the strategy immediately.
- Monitor e-ratio across holding bars; if the e-ratio falls off a cliff after a specific number of bars (e.g., after 3 bars when average holding time is 5 bars), exit the trade early rather than overstaying your welcome and losing the edge.
- Validate strategy robustness across similarly related markets to build higher confidence in the trading system.
- Perform noise tests on historical data by adding and subtracting varying amounts of random noise, then re-testing the strategy to ensure it is not overfit to exact price data.
- Run Monte Carlo tests such as simple reshuffling of trades and random out-of-sample tests or even versus odd days performance comparisons.

## Niyam
- [new/yes] Calculate post-signal Edge Ratio as normalized favorable movement divided by normalized adverse movement; discard any strategy with a negative e-ratio despite good backtests. | entry: at signal generation | exit: exit early if e-ratio falls off a cliff before normal holding time ends | stop: not specified
- [new/yes] Perform strategy robustness noise testing by adding and subtracting varying amounts of random noise to historical price data and re-running backtests. | entry: N/A | exit: N/A | stop: N/A
