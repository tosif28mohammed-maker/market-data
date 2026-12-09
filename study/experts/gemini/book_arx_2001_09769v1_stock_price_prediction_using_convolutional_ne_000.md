# Stock Price Prediction Using Convolutional Neural Networks on a Multivariate Timeseries
स्रोत: book: arx_2001_09769v1_stock_price_prediction_using_convolutional_ne.txt · arx_2001_09769v1_stock_price_prediction_using_convolutional_ne.txt · Gemini ने पढ़ा 2026-12-09 07:19 UTC

## Point-by-point
- Nifty 50 index data (2015-2019) par 9 derived variables (month, day_month, day_week, close_perc, low_perc, high_perc, open_perc, vol_perc, range_perc) ka istemal karke machine learning aur deep learning forecasting models banaye gaye hain.
- Convolutional Neural Network (CNN) ka use karke 1-week (5 trading days: mon, tue, wed, thu, fri) ka multi-step time series forecasting model taiyar kiya gaya hai.
- Teen alag tarike ke CNN models test kiye gaye hain: (1) Univariate input data ke saath close_perc par aadharit, (2) Multivariate multi-channel approach jisme open, high, low, close ke percentage changes ko alag-alag channels ki tarah use kiya gaya hai, (3) Multi-headed CNN model jisme har variable ke liye ek alag sub-model bana kar unke features ko concatenate kiya gaya hai.
- Model training ke liye 2 hafte (10 trading days) ka historical prior data input dene par multivariate multi-channel CNN model ne sabse behtar aur sthir parinam (lowest RMSE) diye hain.

## Niyam
- [new/yes] Nifty 50 index ke liye 2 hafte (10 trading days) ke historical data ka use k करके open, high, low aur close ke percentage changes (open_perc, high_perc, low_perc, close_perc) ko alag-alag channels ki tarah CNN model me feed karein | entry: Agਲੇ hafte ke liye 5 din ki close_perc direction ke aadhar par position lein | exit: Hafte ke aakhri din (Friday) | stop: Number nahi diya
