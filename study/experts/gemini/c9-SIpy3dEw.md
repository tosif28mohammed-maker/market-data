# Mean Reversion Trading Strategy Explained & Backtested – 179% Profit
स्रोत: transcript: Quant Tactics · https://www.youtube.com/watch?v=c9-SIpy3dEw · Gemini ने पढ़ा 2026-12-17 18:16 UTC

## Point-by-point
- Strategy type: Mean reversion combined with trend filters using Bollinger Bands, RSI, ADX, and ATR.
- Indicators used: Bollinger Bands (20 SMA, +/- 2 standard deviations), RSI (Relative Strength Index), ADX (Average Directional Index), and ATR (Average True Range).
- Timeframes: 1-hour chart for execution and short-term indicators, 4-hour chart for higher timeframe trend filtering.
- Long Setup Conditions: 4-hour RSI > 55, 1-hour ADX > 20, 4-hour ADX > 25, and 1-hour closing price falls below the lower Bollinger Band. Enter long on the next candle.
- Long Stop-Loss: Set just below the low of the signal candle minus 4.5 times the ATR.
- Long Exit: Exit when the price closes above the upper Bollinger Band.
- Short Setup Conditions: 4-hour RSI < 45, 1-hour ADX > 20, 4-hour ADX > 25, and 1-hour closing price rises above the upper Bollinger Band. Enter short on the next candle.
- Short Stop-Loss: Set just above the high of the signal candle plus 4.5 times the ATR.
- Short Exit: Exit when the price closes below the lower Bollinger Band.
- Backtest performance mentioned: 179% profit on near perpetual futures over 1 year with a 19.318% max drawdown.

## Niyam
- [new/yes] Go long when 4-hour RSI > 55, 1-hour ADX > 20, 4-hour ADX > 25, and price closes below the lower Bollinger Band on the 1-hour chart. | entry: Next candle open after all conditions are met | exit: When price closes above the upper Bollinger Band | stop: Low of the signal candle minus 4.5 times ATR
- [new/yes] Go short when 4-hour RSI < 45, 1-hour ADX > 20, 4-hour ADX > 25, and price closes above the upper Bollinger Band on the 1-hour chart. | entry: Next candle open after all conditions are met | exit: When price closes below the lower Bollinger Band | stop: High of the signal candle plus 4.5 times ATR
