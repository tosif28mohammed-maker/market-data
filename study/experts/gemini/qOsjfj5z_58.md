# I Backtested a Pairs Trading Strategy… Does It Actually Work?
स्रोत: transcript: Algovibes · https://www.youtube.com/watch?v=qOsjfj5z_58 · Gemini ने पढ़ा 2026-12-30 03:09 UTC

## Point-by-point
- Pairs trading strategy build using cointegrated pairs from S&P 500 daily closing prices starting January 2020.
- Filter candidate pairs using Pearson correlation above 0.98 (optional, 0.95 can also be used).
- Run OLS regression on candidate pairs, extract residuals, and test for stationarity using the Augmented Dickey-Fuller (ADF) test with a p-value below 0.01; rank pairs by ADF statistic with the most negative first.
- Compute a 30-day rolling window for every trading day: look back 30 days, rerun OLS regression to record fresh alpha and beta estimates (hedge ratio) to adapt to drift over time.
- Compute the spread as the residual (actual price of stock two minus the regression-predicted price), recomputed daily using rolling alpha and beta.
- Z-score the spread over a 30-day rolling window.
- Entry rules: Go long the spread (buy stock two, short stock one) when the Z-score drops below minus 1.5; Go short the spread (short stock two, buy stock one) when the Z-score rises above plus 1.5.
- Exit rules: Exit either position when the Z-score reverts back inside 0.5.
- Execution detail: Signal fires on bar I (today's close), order is placed after the close and fills on the following bar (bar I+1 close, or ideally bar I+1 open if open prices are available).
- Position sizing & weighting: Scale the stock one leg by the rolling beta from the regression to ensure dollar-neutral or market-neutral weighting, rather than equal dollar amounts.
- Stop-loss and risk control extension: Implement a stop-loss if the Z-score exceeds 3.0 (indicating the spread is breaking down beyond model expectations) or set a maximum holding period of 30 days.

## Niyam
- [new/yes] Pairs trading Z-score entry: Go long spread (buy stock two, short stock one) when 30-day rolling Z-score of the cointegrated spread drops below -1.5, and go short spread when it rises above +1.5. | entry: Z-score < -1.5 for long spread; Z-score > +1.5 for short spread (filled on bar I+1 close/open) | exit: Z-score returns inside 0.5 | stop: Z-score exceeds 3.0 or max holding period of 30 days
