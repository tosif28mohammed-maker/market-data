# Limit Order Trading Strategy (Rules + Backtest)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=7b9dU8tDYtQ · Gemini ने पढ़ा 2026-12-22 19:59 UTC

## Point-by-point
- Mean reversion strategy tested on NASDAQ 100 using market orders to buy at the close shows an average gain of 0.89% per trade (10.4% CAGR) with capital invested only 18% of the time.
- Modifying the mean reversion strategy to use a limit order rule—buying the next day if today's open is lower than yesterday's close—reduces the number of trades by more than half.
- Using the limit order modification increases the average gain per trade from 0.89% to 1.12%, but overall annual returns drop from 10.4% to 7.6% due to missed trades.

## Niyam
- [new/yes] Mean reversion strategy entry using a limit order condition where today's open is lower than yesterday's close following a buy signal on NASDAQ 100 | entry: Buy the next day using a limit order if today's open is lower than yesterday's close | exit: Mean reversion exit (not explicitly detailed, sell on strength) | stop: number nahi diya
