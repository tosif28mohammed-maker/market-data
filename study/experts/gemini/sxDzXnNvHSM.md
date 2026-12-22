# Trend Following Strategies Explained: Why One Rule Wins in Futures and Struggles in FX
स्रोत: transcript: Delphic Alpha · https://www.youtube.com/watch?v=sxDzXnNvHSM · Gemini ने पढ़ा 2026-12-22 16:01 UTC

## Point-by-point
- Exponentially weighted moving average of daily returns used as a trend signal, where yesterday counts most and older days count less, using a half-life parameter.
- Three half-lives used for trend speeds: 10 days for fast trend, 30 days for medium trend, and 120 days for slow trend.
- Volatility scaling applied to normalize trend averages by dividing each trend average by the market's own volatility, measured as an exponentially weighted standard deviation with a half-life of 32 days.
- Futures market backtest settings: universe size of 80 contracts, holding 5 contracts per side, with a 21-day holding period.
- Crypto market backtest settings: universe size of 70 coins, holding 7 coins per side, with a 15-day holding period.
- US Stocks market backtest settings: universe size of 1500 names, holding 50 names per side, with a 63-day holding period.
- Universe breadth constraint: Strategy performance peaks at an optimal universe size after which adding thinner/illiquid instruments dilutes the signal.

## Niyam
- [new/yes] Multi-timeframe exponential moving average trend signal using 10-day, 30-day, and 120-day half-lives divided by 32-day half-life volatility scaling | entry: Long when scaled moving average trend indicator is positive, Short when negative | exit: Exit after fixed holding period (e.g., 21 days for futures, 15 days for crypto, 63 days for stocks) | stop: Managed via holding period or portfolio risk allocation
