# This Chart Saved Investors in 1929. Here’s What It Says Now
स्रोत: transcript: ETFDb · https://www.youtube.com/watch?v=nzeHM2qV4lI · Gemini ने पढ़ा 2026-12-17 18:16 UTC

## Point-by-point
- Ivy Portfolio allocation model uses five main asset classes (domestic stocks, international stocks, bonds, real estate, and commodities) equally weighted.
- Using 10-month simple moving average (SMA) for Ivy Portfolio: Sell and move to cash if an asset closes below its 10-month SMA at month-end.
- Using 12-month simple moving average (SMA) for Ivy Portfolio: Smoother filter that reduces short-term volatility whipsaws compared to the 10-month model.
- S&P 500 10-month Simple Moving Average strategy: Remain invested while month-end price is above the 10-month SMA, exit to cash if it closes below.
- S&P 500 10-month Exponential Moving Average (EMA) strategy: Gives more weight to recent months, historically reducing false signals since 1995 compared to SMA.
- Implementation rule: Execute moving average asset allocation strategies in tax-advantaged accounts to avoid short-term capital gains tax hits.
- Data adjustment rule: Ensure historical price data is adjusted for dividend reinvestment to prevent calculation errors in moving averages.

## Niyam
- [new/yes] Sell and move to cash when an asset in the Ivy Portfolio closes below its 10-month Simple Moving Average at month-end | entry: Stay invested while month-end price > 10-month SMA | exit: Sell and move to cash when month-end price < 10-month SMA | stop: none
- [new/yes] Hold or exit asset based on 12-month Simple Moving Average month-end close filter for multi-asset portfolios | entry: Hold position when month-end close is above 12-month SMA | exit: Exit position to cash when month-end close is below 12-month SMA | stop: none
- [new/yes] Go long or stay invested in S&P 500 when month-end price is above the 10-month Exponential Moving Average (EMA) | entry: Stay invested when month-end close > 10-month EMA | exit: Exit to cash when month-end close < 10-month EMA | stop: none
