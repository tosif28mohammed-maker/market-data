# Data-Driven Option Pricing using Single and Multi-Asset Supervised Learning
स्रोत: book: arx_2008_00462v2_data_driven_option_pricing_using_single_and_m.txt · arx_2008_00462v2_data_driven_option_pricing_using_single_and_m.txt · Gemini ने पढ़ा 2026-12-09 23:36 UTC

## Point-by-point
- European-style call options par supervised learning (ANN aur XGBoost) lagakar fair price range nikalne ki vidhi di gayi hai.
- Model input ko scale-free banane ke liye log returns, moneyness (S/K), aur time-to-maturity ka prayog kiya gaya hai.
- Output variable ko scale-free banane ke liye (C / K) * 100 ka ratio use kiya gaya hai aur ise 0.1 ki bin width ke sath classification problem banaya gaya hai.
- Approach I me pichle 20 trading days ke daily close prices ke log returns ke order statistics (19 features) + time to maturity + interest rate + moneyness use kiye gaye hain.
- Approach II me OHLC (Open, High, Low, Close) ke 20-day log returns ke means aur covariance matrix ke entries ko features banaya gaya hai.
- Approach III me Approach II ke features ke sath pichle option ki scaled price (C_{t-1}/K) aur mean moneyness (S_bar / K) jodi gayi hai, jo sabse behtar performance deti hai.
- Near-ATM options ke liye condition hai ki |1 - S/K| <= 0.04 ho, time to maturity 3 se 45 din ke beech ho.
- Multiple assets (jaise NIFTY50 aur BANKNIFTY) ke data ko mila kar train karne (combined training) se models ki generalisation aur predictive capability behtar hoti hai.

## Niyam
- [new/yes] Near-ATM European call options ke liye moneyness condition |1 - S/K| <= 0.04 aur time-to-maturity 3 se 45 din ke beech rakhen | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Option pricing model ke output ke liye scale-free target variable (C / K) * 100 ka use karein aur 0.1 ki bin width ke sath 5-bin range banayein | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Approach III feature set me 20-day OHLC log return means, covariance matrix entries, time-to-maturity, interest rate, moneyness, mean moneyness, aur scaled previous option price (C_{t-1}/K) ko ANN ya XGBoost model me feed karein | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Multiple indices (Nifty50 aur BankNifty) ke scale-free option data ko combine karke supervised learning model train karein taaki domain adaptability aur accuracy badhe | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
