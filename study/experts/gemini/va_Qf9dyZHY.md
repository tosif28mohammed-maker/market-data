# Connors RSI(2) Mean Reversion | Backtest Video | S&P 500 (SPY)
स्रोत: transcript: Backtested Strategies · https://www.youtube.com/watch?v=va_Qf9dyZHY · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- Connors 2-period RSI mean reversion strategy backtested on SPY daily bars from 1996 through 2024.
- Uses 200-day SMA as long-term trend anchor, 5-day SMA as short-term trend filter, and 2-period RSI with oversold line at 10.
- Buy signal conditions: Price above 200-day SMA, price below 5-day SMA, and 2-period RSI less than 10.
- Entry execution: Buy at the next bar's open with 100% of available equity when all conditions are met and no position is open.
- Exit execution: Sell entire position at the next bar's open when price closes back up above its 5-day SMA, then move to cash.
- Backtest assumptions: Starts with $10,000 capital, evaluation window 1996-2024, trades execute at next day's open based on closing signals, 1 basis point cost per side, 0% interest on cash.

## Niyam
- [new/yes] Connors 2-period RSI mean reversion buy setup: Buy SPY at open when price is above 200 SMA, below 5 SMA, and 2-period RSI < 10, exiting when price closes above 5 SMA. | entry: Next bar open when Close > 200 SMA AND Close < 5 SMA AND 2-period RSI < 10 | exit: Next bar open when Close > 5 SMA | stop: Number nahi diya
