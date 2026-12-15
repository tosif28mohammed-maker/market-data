# RSI Moving Average Crossover Strategy by CA Sumeet Mongia
स्रोत: transcript: CA Sumeet Mongia · https://www.youtube.com/watch?v=zQJZ_WgDOXs · Gemini ने पढ़ा 2026-12-15 17:44 UTC

## Point-by-point
- Indicator setup: Use RSI with 9-period moving average applied on RSI (RSI moving average crossover).
- Timeframe used in example: 15-minute chart (higher timeframes like hourly, daily, weekly give higher accuracy but larger stop-loss).
- Buy Signal (Crossover): RSI line (purple) crosses above the RSI moving average line (yellow) from below.
- Buy Setup Confirmation: Next candle's closing price must be higher than the high of the signal candle.
- Sell Signal (Crossover): RSI line crosses below the RSI moving average line from above.
- Sell Setup Confirmation: Next candle's closing price must be lower than the low of the signal candle.
- Stop-Loss for Sell Setup: Place stop-loss at the high of the signal candle (or previous candle/setup reference as per context).

## Niyam
- [new/yes] On 15-minute chart, Buy when RSI line crosses above 9-period RSI moving average and next candle closes above the signal candle's high. | entry: Next candle close after bullish crossover and confirmation above signal candle high | exit: Not explicitly specified | stop: Signal candle high or low not explicitly defined for buy, but mentioned for sell setup
- [new/yes] On 15-minute chart, Sell when RSI line crosses below 9-period RSI moving average and next candle closes below the signal candle's low, keeping stop-loss at the signal candle's high. | entry: Next candle close after bearish crossover and confirmation below signal candle low | exit: Not explicitly specified | stop: Signal candle high
