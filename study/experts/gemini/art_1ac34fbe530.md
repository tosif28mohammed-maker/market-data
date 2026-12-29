# Optimal Intrinsic Momentum and SMA Intervals Across Asset Classes
स्रोत: transcript: CXO Advisory (article) · https://www.cxoadvisory.com/technical-trading/optimal-intrinsic-momentum-and-sma-intervals-across-asset-classes/ · Gemini ने पढ़ा 2026-12-29 16:41 UTC

## Point-by-point
- Intrinsic Momentum (IM) Strategy: Invest in an asset (ETF) only when its return over the past 1 to 12 months is positive; otherwise, move to Cash.
- SMA Strategy: Invest in an asset (ETF) only when its current price is above its average monthly price calculated over the last 2 to 12 months; otherwise, move to Cash.
- The study evaluates these strategies across 10 asset class ETFs (DBC, EEM, EMB, LQD, TLT, etc.) using monthly dividend-adjusted closing prices.
- Backtesting results from July 2002 to Nov 2026 show that these momentum and SMA-based switching strategies can significantly reduce maximum drawdown compared to buy-and-hold strategies.

## Niyam
- [known/yes] Invest in asset if return over past 1-12 months is positive, else move to Cash | entry: Return > 0 over lookback period | exit: Return < 0 over lookback period | stop: Cash position
- [known/yes] Invest in asset if current price > average monthly price of last 2-12 months, else move to Cash | entry: Price > SMA(n) where n is 2 to 12 months | exit: Price < SMA(n) | stop: Cash position
