# Mean Reversion Trading Strategy Explained & Backtested – 179% Profit
स्रोत: transcript: Quant Tactics · https://www.youtube.com/watch?v=c9-SIpy3dEw · Gemini ने पढ़ा 2026-12-17 20:27 UTC

## Point-by-point
- Strategy type: Mean reversion combined with trend filters using Bollinger Bands, RSI, ADX, and ATR.
- Timeframes used: 1-hour chart for execution and indicator calculations; 4-hour chart for higher timeframe trend filtering.
- Long entry conditions: 4-hour RSI > 55; 1-hour ADX > 20; 4-hour ADX > 25; 1-hour closing price falls below the lower Bollinger Band. Enter long on the next candle.
- Long stop-loss: Set just below the low of the signal candle minus 4.5 times the Average True Range (ATR).
- Long exit: Exit when the price closes above the upper Bollinger Band.
- Short entry conditions: 4-hour RSI < 45; 1-hour ADX > 20; 4-hour ADX > 25; 1-hour closing price rises above the upper Bollinger Band. Enter short on the next candle.
- Short stop-loss: Set just above the high of the signal candle plus 4.5 times the ATR.
- Short exit: Exit when the price closes below the lower Bollinger Band.

## Niyam
- [new/yes] Go long when 4h RSI > 55, 1h ADX > 20, 4h ADX > 25, and price closes below 1h lower Bollinger Band | entry: Next candle open after signal | exit: When price closes above the upper Bollinger Band | stop: Low of the signal candle minus 4.5 times ATR
- [new/yes] Go short when 4h RSI < 45, 1h ADX > 20, 4h ADX > 25, and price closes above 1h upper Bollinger Band | entry: Next candle open after signal | exit: When price closes below the lower Bollinger Band | stop: High of the signal candle plus 4.5 times ATR
