# Niels Kaastrup-Larsen: Discipline, Drawdown and Trend Following
स्रोत: transcript: In The Money by Zerodha · https://www.youtube.com/watch?v=TMuT5KisUBI · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Systematic trend following relies on non-predictive, adaptive models that simply follow price movements rather than forecasting market directions.
- Risk management is prioritized above everything else; trend followers act as risk managers first and foremost by strictly controlling position exposure and volatility.
- Lookback periods for medium to long-term trend following strategies typically perform better when they are longer than 100 days.
- Avoid optimizing individual markets with specific parameters in backtests to prevent curve-fitting and poor out-of-sample replication.
- Diversification should be implemented across multiple asset classes (currencies, equities, fixed income, energies, agriculture, metals) and multiple lookback speeds or signal generation methods.
- Trend following portfolios traditionally focus on highly regulated, highly liquid exchange-traded futures contracts rather than off-exchange or illiquid alternative assets.
- Notional leverage in CTA/trend-following portfolios can range from 5x to 15x depending on asset classes and volatility, but must be managed via Value at Risk (VaR) or volatility-scaled sizing.
- Exits are critical because they define how much of an open trend profit is actually captured, whereas entries across different models (moving averages vs breakouts) often happen around the same time.
- Long-sided trend following trades often yield higher profitability because long bull markets develop over longer periods, whereas bear markets tend to experience sharp, rapid, V-shaped recoveries often supported by central banks.
- Portfolio drawdowns are a completely natural part of the trend-following lifecycle, with strategies spending a significant portion of time below recent all-time highs.

## Niyam
- [known/yes] Run medium to long-term trend following systems using daily OHLC data with lookback periods greater than 100 days across a diversified basket of highly liquid futures contracts. | entry: Trigger long when price breaks above volatility/breakout bands or moving averages with a lookback > 100 days | exit: Exit or reverse position when trend reversal signals trigger or protective stop-loss/VaR risk limits are reached | stop: Managed via Value at Risk (VaR), portfolio volatility constraints, or trailing technical stops
