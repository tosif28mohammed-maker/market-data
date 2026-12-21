# RSI(2) Pullback: Buy-the-Dip Strategy, BACKTESTED
स्रोत: transcript: Backtested · https://www.youtube.com/watch?v=BgMu2gImsW8 · Gemini ने पढ़ा 2026-12-21 13:49 UTC

## Point-by-point
- Larry Connors RSI(2) pullback strategy tests buying short sharp dips inside an uptrend on daily candles.
- Entry condition requires price to be above the 200-day simple moving average and RSI(2) to cross below 10, executing the buy at the next open.
- Safety stop loss is placed at 2 times the 14-period Average True Range (ATR) below the entry price.
- Exit rule requires waiting for the price close to cross above the 5-day simple moving average, then selling at the next open.
- Risk management involves risking 1% of the account per trade, factoring in real broker spreads and commissions.
- Backtest results show that EUR/USD lost across all timeframes, and Bitcoin results degraded significantly when factoring in historical real-world spreads.
- S&P 500 on daily candles showed consistent performance, making money in both halves of the 9-year test period, passing luck tests, and experiencing a max drawdown of only 2.4%.
- Parameter robustness check using RSI thresholds of 5, 10, or 15 and exits on 5 or 10-candle averages all remained profitable with minimal drawdowns.
- Out-of-sample testing on older S&P 500 data from 2011 to 2017 confirmed profitability and passed luck tests.
- Strategic portfolio application: Combining multiple small-edge uncorrelated strategies can smooth out account drawdowns compared to relying on a single strategy.

## Niyam
- [known/yes] Buy S&P 500 on daily candles when RSI(2) crosses below 10 while price is above the 200-day SMA, with a stop loss at 2x ATR(14) and exit at the next open after close crosses above the 5-day SMA. | entry: Buy at the next open when RSI(2) crosses below 10 and close is above 200-day SMA | exit: Sell at the next open after the close crosses above the 5-day simple moving average | stop: 2 times ATR(14) below the entry price
