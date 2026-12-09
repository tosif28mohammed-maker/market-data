# Forecasting NIFTY 50 benchmark Index using Seasonal ARIMA time series models
स्रोत: book: arx_2001_08979v1_forecasting_nifty_50_benchmark_index_using_se.txt · arx_2001_08979v1_forecasting_nifty_50_benchmark_index_using_se.txt · Gemini ने पढ़ा 2026-12-09 07:19 UTC

## Point-by-point
- Nifty 50 index par Seasonal ARIMA (SARIMA) model apply karke future index values ko forecast karne ka quantitative method bataya gaya hai.
- Model selection ke liye 2009 se 2019 tak ka historical daily/monthly data use kiya gaya hai (post-2008 data taki 2008 ke crash ke baad ke structural changes capture ho sakein).
- SARIMA model ki parameters configuration SARIMA(p,d,q)x(P,D,Q,m) hoti hai jisme non-seasonal terms (p,d,q) aur seasonal terms (P,D,Q,m=12) shamil hain.
- Model optimization aur best parameter combination chunte waqt Akaike Information Criterion (AIC) minimize karne ka method use kiya gaya hai (jisme sabse kam AIC score wala model final select hota hai).
- Model validation ke liye hold-out period (jaise 6 mahine) par MAPE (Mean Absolute Percentage Error) aur RMSE (Root Mean Square Error) calculate karke accuracy check ki jati hai.

## Niyam
- [new/yes] Nifty 50 index ke monthly/daily closing prices par SARIMA model fit karein aur AIC criteria ke adhar par optimal parameters (p,d,q)x(P,D,Q,m) chun kar future trend forecast karein | entry: Model forecast ke anusaar bullish trend par long / index buy | exit: Forecasted horizon ya target period aane par exit | stop: Model error metrics (RMSE/MAPE) ke anusaar risk boundary
