# SECTOR ROTATION Trading Strategy (Backtest And Rules)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=yOvQBxyqX2E · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Strategy tracks a universe of 4 major asset class ETFs: SPY (S&P 500 US Equities), TLT (20+ Year Treasury Bond ETF), EFA (MSCI EAFE Developed Markets ETF), and EEM (MSCI Emerging Markets ETF).
- Relative strength calculation: Measure the percentage price performance / return of each of the 4 ETFs over the past 1 month.
- Portfolio construction: Select the single top-performing ETF based on the 1-month lookback period and invest capital into it.
- Execution and holding period: Hold the selected ETF for 1 month, then re-evaluate relative performance at the end of each month to rotate into the new top-performing asset.

## Niyam
- [new/yes] Calculate 1-month relative price performance across SPY, TLT, EFA, and EEM; allocate 100% capital into the single highest-performing ETF for a 1-month holding period, rebalancing monthly. | entry: At the monthly rebalance date, calculate the 1-month return for SPY, TLT, EFA, and EEM. Buy the ETF with the highest return. | exit: Hold for 1 month, then sell/rotate if another ETF takes the top 1-month relative performance ranking. | stop: number nahi diya
