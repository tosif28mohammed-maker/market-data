# Best Mean Reversion Strategy // Connor's Double 7s Strategy
स्रोत: transcript: Ali Casey | StatOasis · https://www.youtube.com/watch?v=2CwM3u_8daY · Gemini ने पढ़ा 2026-12-11 09:20 UTC

## Point-by-point
- Larry Connors ki Double 7s mean reversion strategy ko SPY (S&P 500 ETF) ya anya stocks/indices par lagaya jata hai.
- Entry condition: Jab current bar ka close, pichle 6 dinon (6 bars) ke sabse nishchrit close se kam ho (yani 7th day low close), aur price 200-day SMA ke upar ho.
- Exit condition: Jab current bar ka close, pichle 6 dinon ke sabse uchch close se adhik ho.
- Stop-loss aur target: Koi stop-loss ya profit target nahi rakha jata hai.
- Backtest results (SPY par 1993 se): Win rate ~76%, Max drawdown 12.7%, CAGR 8.25%, exposure < 30%.
- Portfolio approach: Is strategy ko multiple uncorrelated stocks (jaise Tesla, AMD, Adobe, Netflix, Procter & Gamble, Intel, Shopify, Nvidia, Google, Amazon, Applied Materials, Apple) par ek sath chalaney par portfolio compounding annual growth rate ~28.5% tak ho sakti hai.

## Niyam
- [known/yes] Jab close pichle 6 dinon ke lowest close se kam ho aur price 200 SMA ke upar ho, toh long entry karein; jab close pichle 6 dinon ke highest close se adhik ho toh exit karein. | entry: Close < Lowest close of past 6 days AND Close > 200 SMA | exit: Close > Highest close of past 6 days | stop: number nahi diya
