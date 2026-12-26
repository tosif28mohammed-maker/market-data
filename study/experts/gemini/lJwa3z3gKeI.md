# Quant Built Part 26 Backtesting Without Fooling Yourself
स्रोत: transcript: Teo Zeng · https://www.youtube.com/watch?v=lJwa3z3gKeI · Gemini ने पढ़ा 2026-12-25 23:07 UTC

## Point-by-point
- Moving average or technical rules must not use today's close for same-day execution; data must be available and lagged appropriately to prevent look-ahead bias.
- Corporate actions like stock splits (e.g., 4-for-1) and dividends must be properly adjusted in accounting, price, and share counts to avoid artificial losses or returns.
- Database survivor bias occurs when closed funds, failed companies, or delisted stocks are excluded; historical universes must include exits and correct delisting returns.
- Multiple testing and data mining inflate backtest performance; testing thousands of parameter variations or rules requires adjusting performance thresholds using expected maximums and deflation methods.
- Cross-validation on financial time series with overlapping labels (e.g., forward 20-day returns) causes data leakage, requiring purging and embargoing of training folds.
- Standard Sharpe ratio estimates have high standard errors and are sensitive to serial correlation, non-normality (skewness and kurtosis), and data smoothing/bailed mark mechanisms.
- Capital allocation and trading strategy deployment should use meta-strategies, capital ramps, and monitoring (such as super-martingale/e-processes) rather than trusting raw backtest Sharpe ratios.

## Niyam
