# Crude Oil Trading Strategies (Backtest & Settings)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=xkEKJ7GJnt0 · Gemini ने पढ़ा 2026-12-17 20:27 UTC

## Point-by-point
- Crude oil strategy rule 1: Calculate the 25-day average of the daily high minus the daily low (Average True Range type range calculation over 25 days).
- Crude oil strategy rule 2: Day of the week must be either Tuesday or Thursday.
- Crude oil strategy rule 3: Today's close must be lower than yesterday's close minus the 25-day average range value calculated in rule 1.
- Crude oil strategy rule 4: Exit/sell position at the close of the next trading day.
- Backtest results mentioned: 341 trades, average gain per trade 0.25, win rate 58%, and average winner larger than average loser on Crude Oil Futures.

## Niyam
- [new/yes] Go long on crude oil futures when today's close is lower than yesterday's close minus the 25-day average of (daily high minus daily low), specifically on a Tuesday or Thursday, and exit at the close of the next trading day. | entry: Buy/Long at the close when today's close < (yesterday's close - 25-day average of (high - low)) and day is Tuesday or Thursday | exit: Sell/Exit at the close of the next trading day | stop: number nahi diya
