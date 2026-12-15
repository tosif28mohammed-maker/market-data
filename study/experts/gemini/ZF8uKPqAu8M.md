# I Backtested the ORB Breakout + Pullback Strategy (5 Years of Data)
स्रोत: transcript: Trading Steady · https://www.youtube.com/watch?v=ZF8uKPqAu8M · Gemini ने पढ़ा 2026-12-15 17:44 UTC

## Point-by-point
- Strategy uses 15-minute Opening Range (ORB) defined by the first 15 minutes of the market session.
- Standard ORB entry: Long when price breaks and closes above the 15-minute high.
- Pullback strategy: Switch to 5-minute timeframe, define range using first 3 candles (15 mins total). Wait for price to break out, pull back into the range, and show a rejection candle (closing back inside the range).
- Entry for pullback: Triggered when price breaks the high of the rejection/pullback candle.
- Stop-loss logic: Placed at the low of the opening range or the low of the pullback candle.
- Backtest result: Pullback strategies often miss the strongest momentum moves, as high-momentum stocks rarely pull back to the opening range.
- Mid-point entry: Testing entry at the mid-point of the opening range also failed, as it often led to being stopped out by volatility.
- Filter: A breakout must be at least 1*ATR to be considered valid for entry.

## Niyam
- [known/yes] 15-minute ORB Breakout with 1*ATR filter | entry: Close above 15-min high | exit: 1.5x Risk-Reward target | stop: Low of the 15-min range
- [new/yes] 5-min ORB Pullback Rejection | entry: Break of the high of the pullback rejection candle | exit: 1.5x Risk-Reward target | stop: Low of the pullback candle or ORB low
