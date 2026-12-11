# Designing Efficient Pair-Trading Strategies Using Cointegration for the Indian Stock Market
स्रोत: book: arx_2211_07080v1_designing_efficient_pair_trading_strategies_u.txt · arx_2211_07080v1_designing_efficient_pair_trading_strategies_u.txt · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Train period for cointegration: Jan 1, 2018 to Dec 31, 2020 using daily close prices of top 10 stocks in NSE sectors (Auto, Banking, IT, Pharma, Realty).
- Test period: Jan 1, 2021 to Dec 31, 2021 with initial investment of 100,000 units per asset (total 200,000 units per pair portfolio).
- Cointegration test: Use python statsmodels coint function; pairs with p-value < 0.05 are considered cointegrated.
- OLS Regression Model: Stock with higher mean close price is the independent/predictor variable (asset1) and lower mean close price is the target variable (asset2).
- Z-score calculation: Compute ratio of asset1 close to asset2 close. Standardize ratio by subtracting mean (0) and dividing by standard deviation (1) to get Z-score, with upper limit = 1 and lower limit = -1.
- Trading Signals: If Z-score > upper limit (1), short asset1 and long asset2. If Z-score < lower limit (-1), long asset1 and short asset2.
- Position execution: Track first-order differences of signals to identify triggers (1 for long trigger, -1 for short trigger, 0 for no action).

## Niyam
- [new/yes] Cointegrated pair trading strategy using OLS residuals and Z-score spread limits of 1 and -1 on daily close prices | entry: When Z-score of price ratio crosses above +1 (Short asset1, Long asset2) or crosses below -1 (Long asset1, Short asset2) | exit: When spread reverts to historical mean / Z-score crosses zero line | stop: Number nahi diya
