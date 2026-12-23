# How I Programmed RSI 2 Period Trading Strategy in MultiCharts (Larry Connors Strategy)
स्रोत: transcript: The Transparent Trader · https://www.youtube.com/watch?v=FuqliSKLvVE · Gemini ने पढ़ा 2026-12-23 15:55 UTC

## Point-by-point
- Larry Connors 2-period RSI mean reversion strategy coded in MultiCharts (PowerLanguage) for S&P 500 daily charts.
- Rule 1: Daily closing price must be above its 200-period moving average.
- Rule 2: 2-period RSI crosses below the oversold level of 5 (or optimized up to 20).
- Rule 3: Buy on the close of the bar (or next bar open for live execution).
- Rule 4: Exit/Sell when the daily bar closes above its 5-period moving average (or optimized moving average).
- Optimization tests show raising RSI oversold level to 20 and exit moving average to 25 changes performance and trade frequency.
- Strategy does not include a physical stop-loss as per Larry Connors' original design, though the presenter recommends adding one for personal risk management.

## Niyam
- [known/yes] S&P 500 par 200-EMA ke upar close aur 2-period RSI ke 5 ke neeche cross par buy, aur 5-period moving average ke upar close par exit karein | entry: Buy on close when close > 200 period moving average and 2-period RSI crosses below 5 | exit: Sell on close when close > 5 period moving average | stop: number nahi diya
