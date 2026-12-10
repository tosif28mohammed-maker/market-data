# Volatility Modeling of Stocks from Selected Sectors of the Indian Economy Using GARCH
स्रोत: book: arx_2105_13898v1_volatility_modeling_of_stocks_from_selected_s.txt · arx_2105_13898v1_volatility_modeling_of_stocks_from_selected_s.txt · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Historical stock price data from Jan 1, 2010, to Apr 30, 2021, extracted from Yahoo Finance for NSE-listed stocks in the auto and banking sectors.
- Auto sector top stocks analyzed: Maruti Suzuki India (MSZ), Mahindra and Mahindra (MAH), Tata Motors (TAM), Bajaj Auto (BAJ), and Hero MotoCorp (HMC).
- Banking sector top stocks analyzed: HDFC Bank (HDB), ICICI Bank (ICB), Axis Bank (AXB), Kotak Mahindra Bank (KMB), and State Bank of India (SBI).
- Daily volatility is computed as the standard deviation of daily returns, scaled to monthly volatility by multiplying by square root of 21 and annual volatility by square root of 252.
- Log return series computed using natural log differences multiplied by 100.
- Fitted GARCH (1,1), GJR-GARCH (1,1,1), and EGARCH (1,1,1) models to capture volatility clustering and asymmetric impact of news where negative returns create higher volatility impact than positive returns.
- EGARCH model demonstrates superior fit compared to symmetric GARCH and GJR-GARCH based on lower Bayesian Information Criterion (BIC) in most auto and banking stocks.
- Volatility forecasting executed using fixed window (constant 5-day training window) and expanding window methods for out-of-sample data from Jan 1, 2021, to Apr 30, 2021.

## Niyam
- [new/yes] Fit EGARCH(1,1,1) model on stock return series using log returns to forecast conditional volatility and evaluate forecast accuracy using MAE and RMSE. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Use fixed window forecasting method based on the previous 5 days of volatility values to forecast volatility values for the next 5 days. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Use expanding window forecasting method where the size of the training window increases with each round of forecasting. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
