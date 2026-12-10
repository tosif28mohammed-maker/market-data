# Robust Analysis of Stock Price Time Series Using CNN and LSTM-Based Deep Learning Models
स्रोत: book: arx_2011_08011v2_robust_analysis_of_stock_price_time_series_us.txt · arx_2011_08011v2_robust_analysis_of_stock_price_time_series_us.txt · Gemini ने पढ़ा 2026-12-10 08:53 UTC

## Point-by-point
- Bharat Forge stock data from Dec 31, 2012 to Jan 9, 2015 captured at 5-minute intervals was used for deep learning model experiments.
- Data was organized in weekly sequences from Monday to Friday, utilizing 19,500 records for training and 20,500 records for testing.
- Univariate and multivariate models were built using Convolutional Neural Networks (CNN) and Long Short-Term Memory (LSTM) networks for multi-step walk-forward forecasting of stock open values.
- CNN#1 (univariate previous 1 week data) took an average of 83.42 seconds to execute with an RMSE/Mean ratio of 0.0066.
- CNN#2 (univariate previous 2 weeks data) proved to be the most accurate model with an RMSE/Mean ratio of 0.00625 and an average execution time of 87.29 seconds.
- CNN#3 (multivariate previous 2 weeks data using open, high, low, close, and volume) executed in 116.45 seconds with an RMSE/Mean ratio of 0.009.
- LSTM#1 (univariate previous 1 week data) executed in 330.75 seconds with an RMSE/Mean ratio of 0.0071.
- LSTM#2 (univariate previous 2 weeks data) executed in 544.42 seconds with an RMSE/Mean ratio of 0.0071.
- LSTM#3 (univariate encoder-decoder previous 2 weeks data) executed in 306.41 seconds with an RMSE/Mean ratio of 0.0083.
- LSTM#4 (multivariate encoder-decoder previous 2 weeks data) executed in 838.92 seconds with an RMSE/Mean ratio of 0.0115.
- Overall, CNN-based models outperformed LSTM counterparts in both execution speed and forecasting accuracy.

## Niyam
- [new/yes] Use univariate previous 2 weeks open price data with a CNN architecture (CNN#2) for walk-forward stock price opening value forecasting. | entry: Predict open values for the next week using past 2 weeks univariate open data | exit: End of week walk-forward validation step | stop: number nahi diya
- [new/yes] Use univariate previous 1 week open price data with a CNN architecture (CNN#1) for fast execution stock price opening value prediction. | entry: Predict open values for the next week using past 1 week univariate open data | exit: End of week walk-forward validation step | stop: number nahi diya
- [new/yes] Deploy multivariate CNN architecture (CNN#3) using previous 2 weeks data across open, high, low, close, and volume channels. | entry: Predict next 5 days open values using multi-channel historical variables | exit: End of week walk-forward validation step | stop: number nahi diya
