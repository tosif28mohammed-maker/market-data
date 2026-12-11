# The 4 backtesting techniques behind WINNING strategies.
स्रोत: transcript: Unbiased Trading · https://www.youtube.com/watch?v=W722Ca8tS7g · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- Parameter Sensitivity Test: Check how small changes in parameter values (e.g., changing moving average period from 20 to 22, or RSI periods) affect performance to avoid overfitting. A robust strategy shows smooth performance across a cluster of parameter ranges rather than complete cliff edges or magical single-number spikes.
- Walk-Forward Optimization: Split data into training (in-sample) and testing (out-of-sample) periods and roll it forward through time. Consistency in performance between training and testing data validates a real edge, whereas complete failure in out-of-sample data indicates curve-fitted noise.
- Stress Testing: Throw worst-case scenarios at a strategy by testing through historical crashes (e.g., 2008, 2020, flash crashes), increasing slippage (e.g., from 0.01% to 1% or 10%), doubling commissions, and introducing execution delays (e.g., changing signal-to-execution time from instant to 1 to 5 days later) to verify robustness.
- Monte Carlo Simulations: Randomize historical trade sequences thousands of times to shuffle trade order and reveal the true risk range and maximum drawdown possibilities. This tests whether account size and position sizing can psychologically and financially survive an unlucky sequence of trades.

## Niyam
- [new/yes] Run parameter sensitivity analysis by slightly tweaking strategy parameters (e.g., moving average or RSI length by +/- 1 to 2 units) to ensure performance degrades smoothly rather than showing sharp cliffs or isolated spikes. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Perform walk-forward optimization by dividing historical data into rolling in-sample training periods (e.g., 1 year) and out-of-sample testing periods (e.g., 0.5 years) to validate out-of-sample profitability. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Stress test trading strategies in backtests by doubling commissions, tripling slippage, and introducing execution delays of 1 to 5 days to verify if profitability survives adverse execution friction. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Run Monte Carlo simulations by reshuffling historical trade sequences thousands of times to identify the widest possible drawdown and risk range. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
