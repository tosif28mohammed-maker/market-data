# Quant-Trader zeigt, wie er profitable Strategien entwickelt (Research, Backtest und Ausführung)
स्रोत: transcript: Luis Trompeter  · https://www.youtube.com/watch?v=NyBdOH3rI1o · Gemini ने पढ़ा 2026-12-26 15:02 UTC

## Point-by-point
- Forex New Year Strategy: Currencies against the US dollar show seasonality around the turn of the year, where currencies tend to rise in December and fall in January.
- Data source used for research and backtesting: European Central Bank (ECB) daily reference exchange rates converted to USD equivalents.
- In-Sample vs Out-of-Sample Validation: Divide historical data into an in-sample optimization period (1999/2000 to 2017/18) and an out-of-sample unseen period (2018/19 onwards) to avoid curve-fitting/overfitting.
- Parameter Robustness Check: Ensure entry and exit days are robust by checking that neighboring parameter values (e.g., entering one day earlier or later) yield similarly profitable results rather than isolated spikes.
- Portfolio Diversification across Currencies: Instead of trading only Euro-Dollar (EUR/USD), test and combine multiple currency pairs (such as NZD/USD, AUD/USD, SEK/USD) to form a multi-asset seasonal portfolio.
- Execution details: Long positions initiated before the end of the year (e.g., mid-December) and short positions or alternate entries initiated around January 1st to January 8th depending on currency heatmap results.

## Niyam
- [new/yes] Go long on NZD/USD (or selected currency pairs based on heatmap optimization) starting December 15th to December 17th and hold until the end of the year (December 31st). | entry: December 15th to December 17th | exit: December 31st | stop: number nahi diya
- [new/yes] Go short or execute inverse seasonal positioning in January (e.g., starting January 1st) for currencies where the turn-of-the-year reversal pattern applies. | entry: January 1st | exit: January 3rd to January 8th or end of January | stop: number nahi diya
