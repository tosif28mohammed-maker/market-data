# How to avoid trading strategies that degrade quickly - Timothy Masters
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=1RKz9v_0WDo · Gemini ने पढ़ा 2026-12-27 22:33 UTC

## Point-by-point
- Out-of-sample (OOS) data must be preserved and used as a final test only once or very rarely, because reusing OOS data to choose the 'better' system introduces an optimistic bias and selects the luckiest system rather than the best system.
- Monte Carlo permutation tests (performing at least 100, ideally 1,000+ permutations) should be used heavily during the in-sample development phase to check if a trading system's performance is due to genuine predictive patterns or just random noise/overfitting without wasting precious OOS data.
- When permuting daily price series containing open, high, low, close, separate the open-to-close returns and close-to-open returns, permute them independently, and then reconstruct to avoid artificial large gaps.
- Perform parameter sensitivity tests and look for a 'flat top' in the performance curve around the optimum parameter; if the curve is a sharp peak, the system is too fragile and should be discarded.
- Use Incomplete Beta Distribution to calculate bounds on winning and losing trade probabilities over future horizons, helping monitor if a trading system is degrading (e.g., if expected loss frequency exceeds statistical bounds).
- Be cautious with OOS trades as they are just a random sample and not direct predictors of future trades; extreme wins and losses will be more frequent in live trading than the OOS sample suggests.
- To accurately simulate extreme drawdowns using OOS trades, use a double-bootstrap method (taking a bootstrap sample of trades, then 1,000 bootstrap samples from that, repeated 1,000 times), though it requires heavy computing time.
- Calculate 'Profit Factor' using fine-grained mark-to-market data (intraday or daily steps) across the entire trade lifespan rather than just closed trade net returns, as it accounts for hidden intra-trade volatility and correlates best with out-of-sample robustness.
- Increase indicator entropy by spreading out the data distribution using non-linear transformations like logs, square roots, cube roots, sigmoid functions, or hyperbolic tangents, checking histograms before and after.
- Test strategy robustness against non-stationarity or regime changes by running a series of rolling forward tests (looking 1 day ahead, 2 days ahead, up to N days ahead) to find the performance 'knee' where the system degrades.
- Calculate the trend-following component of returns by comparing the system's actual return against a random system (same number of long/short/neutral positions randomly scattered) to evaluate whether the system's profit comes from genuine market-timing intelligence or just riding a long-term trend.

## Niyam
- [new/yes] Run at least 100 to 1,000 Monte Carlo permutation tests on training data to verify if a strategy's edge is real or caused by over-fitting/luck before touching out-of-sample data. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Optimize parameters by checking sensitivity curves and ensure there is a broad 'flat top' around the optimum; reject systems with sharp needle-like peaks. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Calculate Profit Factor using fine-grained mark-to-market fluctuations throughout the entire open trade duration rather than just final closed trade returns. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Apply non-linear transformations (logs, square roots, sigmoid, or tanh) on indicators if their histograms are heavily clustered, in order to increase entropy and improve training performance. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Test strategy degradation over time by running rolling forward tests from 1 day ahead up to 100 days ahead to find the exact 'knee' where performance drops sharply. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Evaluate strategy intelligence by subtracting the return of a random system (which takes long/short/neutral positions randomly with the same frequency) from the actual system return. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
