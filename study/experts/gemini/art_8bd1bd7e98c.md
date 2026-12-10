# Defactoring Methodology of Nifty Factor Indices: Momentum, Alpha, Beta, Quality, Value, Low Volatility
स्रोत: transcript: ValuePickr forum (article) · https://forum.valuepickr.com/t/defactoring-methodology-of-nifty-factor-indices-momentum-alpha-beta-quality-value-low-volatility/226445 · Gemini ने पढ़ा 2026-12-10 07:37 UTC

## Point-by-point
- Nifty Factor Indices (Smart Beta indices) weight stocks using factor tilt methodology, multiplying free-float market capitalization with a Normalized Momentum Score (calculated similarly to the Sharpe ratio to penalize high volatility).
- Momentum index z-score standard deviation and mean are calculated from the sample of eligible stocks in the parent index rather than the broad market population.
- Alpha index is rebalanced quarterly and uses Jensen's Alpha via a regression model (intercept where index returns equal zero or risk-free rate) to overweight stocks climbing independently of the index.
- Beta index weights stocks based on amplifying index returns (e.g., beta of 1.5), using past six years of financial results and one year of trading data, which disqualifies younger/demerged stocks (like Jio, Paytm, etc.).
- Value index calculates z-scores based on Earnings-to-Price (E/P), Book Value-to-Price (B/P), Sales-to-Price (S/P), and Dividend Yield without mechanisms to avoid value traps (missing OPM, Debt-to-Equity, promoter pledge).

## Niyam
- [new/yes] Calculate stock weight in Momentum smart beta indices by multiplying free-float market capitalization with the stock's normalized momentum score derived from sample eligible stocks of the parent index. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Construct Alpha index portfolios by rebalancing quarterly and weighting stocks using Jensen's Alpha intercept from regression model where index returns are set to zero. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Filter and weight stocks for Beta factor index using past six years of financial results and one year of trading data to measure return amplification relative to index returns. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Calculate Value index z-scores using Earnings-to-Price (E/P), Book Value-to-Price (B/P), Sales-to-Price (S/P), and Dividend Yield factors without additional value trap filters. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
