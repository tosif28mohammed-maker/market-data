# Nifty VWAP Strategy Live Replay | 31 Dec 2026 | 2 SL ke baad T1 Hit 🎯 | Real Trades, Real Data
स्रोत: transcript: DHAN KI SOCH · https://www.youtube.com/watch?v=10dfeP8G4bo · Gemini ने पढ़ा 2027-01-01 03:24 UTC

## Point-by-point
- Nifty 5-minute VWAP Rejection Strategy ka clear mechanical rule setup hai jise intraday me backtest kiya ja sakta hai.
- Directional Bias Filter: Agar price VWAP ke upar trade kar raha ho toh sirf Long (Buy) trades lene hain; agar VWAP ke neeche ho toh sirf Short (Sell) trades lene hain.
- Signal Candle Formulation: VWAP ke paas rejection candle banni chahiye. Long trade ke liye 5-minute candle VWAP ke neeche dip kare lekin close VWAP ke upar de. Short trade ke liye candle VWAP ke upar wick banaye lekin close VWAP ke neeche de.
- Entry Rule: Long side me signal candle ka high tootne par next candle me entry li jaati hai. Short side me signal candle ka low tootne par entry li jaati hai.
- Stop-Loss Rule: Signal candle ke opposite extreme par stop loss lagaya jaata hai (long ke liye signal candle ka low, short ke liye high).
- Targets & Exit: Target 1 risk ka 3 guna (1:3 R:R) hota hai aur Target 2 risk ka 5 guna (1:5 R:R). Agar Target 2 session ke dauran hit na ho toh 3:25 PM par market close hone se pehle bachi hui position exit ki jaati hai.

## Niyam
- [new/yes] Nifty 5-min chart par VWAP rejection setup: Jab price VWAP ke upar ho aur koi 5-min candle VWAP ke neeche dip karke wapas VWAP ke upar close ho, toh signal candle ka high break hote hi long entry lein; stop loss signal candle ka low, Target 1 = 3x risk (1:3), Target 2 = 5x risk (1:5), aur 3:25 PM par open position exit karein. | entry: Signal candle ka high break hone par agle candle me buy entry | exit: Target 1 = 1:3 risk-reward, Target 2 = 1:5 risk-reward; agar target na mile toh 3:25 PM par close | stop: Signal candle ka low
- [new/yes] Nifty 5-min chart par VWAP rejection short setup: Jab price VWAP ke neeche ho aur koi 5-min candle VWAP ke upar spike karke wapas VWAP ke neeche close ho, toh signal candle ka low break hote hi short entry lein; stop loss signal candle ka high, Target 1 = 3x risk (1:3), Target 2 = 5x risk (1:5), aur 3:25 PM par exit karein. | entry: Signal candle ka low break hone par sell/short entry | exit: Target 1 = 1:3 risk-reward, Target 2 = 1:5 risk-reward; 3:25 PM par exit | stop: Signal candle ka high
