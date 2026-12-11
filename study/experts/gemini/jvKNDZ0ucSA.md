# I Backtested RSI Trading Strategy for 6 Years (6,047% Return)
स्रोत: transcript: Quant Tactics · https://www.youtube.com/watch?v=jvKNDZ0ucSA · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- RSI ko 30-70 overbought/oversold extreme fade karne ke bajaye ek trend momentum indicator ke roop me istemal kiya gaya hai (50 ke upar bull, 50 ke niche bear).
- Signal A (Momentum Cross): RSI ke upar 9-period EMA plotted hota hai; jab RSI us EMA ko upar ki taraf cross kare aur wo EMA 50 ke upar ho, to entry milti hai.
- Signal B (50 Level Retest): Jab RSI 56 ke upar jaakar wapas 44 se 55 ke zone me pullback kare aur RSI ki 9-period EMA 50 ke upar bani rahe, tab entry hoti hai.
- Common Entry Conditions: Price 200-period EMA ke upar honi chahiye aur volume > 0 hona chahiye.
- Stop Loss: Entry price se 1.5 times ATR (Average True Range) niche dynamically set hota hai.
- Exit Rule: Jab 20-period EMA 50-period EMA ko niche ki taraf cross kare, tab position exit ki jati hai.
- Backtest Timeframes: 1-hour se lekar 12-hour tak test kiya gaya, jisme 4-hour chart par sabse behtareen risk-to-reward aur 6,047% return (18.5% max drawdown ke sath) mila.

## Niyam
- [new/yes] 200 EMA ke upar price hone par, 9-period EMA on RSI ke upar RSI ke cross hone par (jab EMA 50 ke upar ho) long entry lein, 1.5x ATR stop loss aur 20/50 EMA cross exit ke sath | entry: RSI crosses above its 9-period EMA when the EMA is > 50 and price > 200 EMA | exit: 20-period EMA crosses below 50-period EMA | stop: 1.5 times ATR below entry price
- [new/yes] 200 EMA ke upar price hone par, jab RSI 56 ke upar jaane ke baad 44-55 zone me pullback kare aur 9-period RSI EMA 50 ke upar ho, tab long entry lein | entry: RSI pulls back to 44-55 zone after being > 56, while 9-period RSI EMA > 50 and price > 200 EMA | exit: 20-period EMA crosses below 50-period EMA | stop: 1.5 times ATR below entry price
