# On the Pricing of Currency Options under Variance Gamma Process
स्रोत: book: arx_2009_14113v1_on_the_pricing_of_currency_options_under_vari.txt · arx_2009_14113v1_on_the_pricing_of_currency_options_under_vari.txt · Gemini ने पढ़ा 2026-12-10 04:27 UTC

## Point-by-point
- Variance Gamma (VG) model outperforms the modified Black-Scholes model in pricing USD-INR currency options across all volatility regimes by controlling kurtosis and skewness.
- USD-INR option contracts with daily volume greater than 100 should be considered to filter out illiquid contracts for robust analysis.
- Model calibration using historical daily log-returns via Nelder-Mead optimization provides parameters such as volatility (sigma), skewness (theta), and kurtosis factor (nu).
- Out-of-sample performance evaluation using Mean Absolute Relative Error (MAPE) demonstrates that the Variance Gamma model yields significantly lower pricing errors compared to Black-Scholes.

## Niyam
- [new/yes] Filter USD-INR currency option contracts by maintaining a minimum trading volume greater than 100 to eliminate illiquid contracts before pricing or backtesting. | entry: Filter contracts with volume > 100 | exit: Not applicable | stop: Not applicable
