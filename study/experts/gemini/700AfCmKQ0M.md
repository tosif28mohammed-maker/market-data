# Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks
स्रोत: transcript: Trading Edge by PhonePe Invest · https://www.youtube.com/watch?v=700AfCmKQ0M · Gemini ने पढ़ा 2026-12-06 03:36 UTC

## Point-by-point
- Strategy Monthly timeframe par momentum stocks khojne aur multi-year hold karke 2x-4x returns generate karne ke liye design ki gayi hai.
- Screening frequency: Mahine ke aakhiri din (last trading day) jab monthly candle close ho jaye, tab scanner run karna hai.
- Indicators: RSI (default length, upper band 60, lower band 40) aur 20 EMA (Exponential Moving Average) monthly chart par.
- Stock selection filter: Stock ki monthly RSI strictly 60 se 65 ke range ke beech honi chahiye (RSI >= 60 and RSI <= 65). Agar RSI > 65 ho ya < 60 ho toh reject karein.
- Entry mechanism: Agle mahine ke shuru me signal candle ke high par buy order lagayein; jab agla month pichhle month ka high break kare tab entry execute hoti hai.
- Trailing Stop-Loss / Exit rule: 20 EMA ko trail karein. Exit tabhi hoga jab: (1) Ek monthly candle 20 EMA ke niche close ho, AUR (2) Us candle ka low agle mahine break ho jaye. Agar 20 EMA ke niche close hokar low break nahi hota toh exit nahi karna.
- Macro Market Filter: Agar Nifty ka monthly RSI 40 ke niche chala jaye (bearish territory), toh koi nayi fresh long entry nahi leni; existing positions ko as-it-is hold karna hai.
- Portfolio / Diversification constraints: Ek mahine me maximum 5 stocks me hi nayi entry lein.
- Position Sizing: Risk per trade capital ka 0.25%, 0.5%, 1%, ya 1.5% rakhein. Initial risk = (Entry Price - 20 EMA value at entry).
- Existing Portfolio Exit filter: Purane underperforming stocks (jaise Yes Bank) ko early exit karne ke liye bhi yahi 20 EMA monthly close + low breakdown rule use karein.

## Niyam
- [new/yes] Monthly candle close par jin stocks ka RSI 60 se 65 ke beech ho, unme agle month us candle ke high break hone par Long enter karein | entry: Mahine ke last day close hone par scanner run karein; agle month pichhle month ki candle ke High ke upar buy limit/stop order lagakar entry lein | exit: Jab koi monthly candle 20 EMA ke niche close de aur uske baad wali candle us candle ka Low break kar de tab poori position exit karein | stop: Initial position sizing stop-loss entry ke waqt 20 EMA ki price level ko manein; trailing exit 20 EMA close + low break par hoga
- [new/yes] Monthly 20 EMA two-step exit confirmation: Sirf 20 EMA ke niche close hone par exit na karein, us candle ka low break hona zaroori hai | entry: NA (Exit rule) | exit: Monthly candle 20 EMA ke niche close ho + subsequent candle us bearish candle ka low break kare | stop: NA
- [new/yes] Macro Regime Filter: Agar Nifty benchmark index ka monthly RSI 40 ke niche slip ho jaye, toh nayi fresh equity long entries poori tarah suspend karein | entry: Nayi buying band karein jab tak Nifty monthly RSI < 40 ho | exit: Existing holdings ko as-it-is system ke exit rule (20 EMA breakdown) ke mutabiq hold karein | stop: NA
- [new/yes] Monthly momentum strategy me maximum 5 stocks per month ki allocation limit rakhein aur position size per-trade risk (0.25% se 1.5%) ke hisaab se calculate karein | entry: Screened candidate stocks me se maximum 5 stocks per month chunein | exit: System exit rule ke mutabiq | stop: Per-trade risk amount = Capital * Risk% (0.25%, 0.5%, 1%, ya 1.5%); Quantity = Risk Amount / (Entry Price - 20 EMA Price)
