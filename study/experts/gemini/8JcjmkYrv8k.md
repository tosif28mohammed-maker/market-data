# RSI 2 Strategy: 90% Win Rate, 33 Years Backtested
स्रोत: transcript: Backtested Trading Only · https://www.youtube.com/watch?v=8JcjmkYrv8k · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Larry Connors RSI 2 Strategy backtested on S&P 500 (SPY) daily data from 1993 to November 2026 (33 years).
- Rule 1: Trade only when price is above its 200-day moving average (uptrend filter).
- Rule 2: RSI length is 2. When 2-period RSI drops below 10, buy on the next day's open.
- Rule 3: Exit / sell when price closes above its 5-day moving average (usually takes 3 to 4 days).
- No stop-loss is used in the original strategy; holding through drawdowns until the price bounces works because the underlying market recovers.
- Backtest results on S&P 500: 268 trades, 75% win rate, average win 1.2%, average loss -1.4%, max drawdown 15%.
- Adding any stop-loss (1%, 2%, 5%) degrades performance, lowers profit, and cuts win rate because it exits right before the bounce.
- Strategy spends only about 10% of the time in the market (approx. 8 trades per year), which causes it to underperform a simple buy-and-hold index strategy over long horizons.
- Testing 192 variations of parameters showed that no variation outperformed a simple buy-and-hold over both in-sample and out-of-sample periods.

## Niyam
- [known/yes] Larry Connors RSI 2 mean-reversion strategy: Buy at open when price > 200 SMA and 2-day RSI < 10, and exit when price closes > 5-day SMA. | entry: Next open when Price > 200 SMA and 2-day RSI < 10 | exit: Close when Price > 5-day SMA | stop: Number nahi diya (No stop-loss used)
