# Backtested Opening Range Breakout : Here’s the Truth
स्रोत: transcript: Alex Sullivan · https://www.youtube.com/watch?v=nLyCQsBM8Wg · Gemini ने पढ़ा 2026-12-22 19:59 UTC

## Point-by-point
- Mark the high and low of the first 5 minutes of the US stock market open (9:30 to 9:35 New York time).
- Check the direction of the first 5-minute candle: if it closes up, only take buy trades; if it closes down, only take short trades; if it closes flat, do not trade.
- Use a stop order for entry at the edge of the range (buy stop at the high or sell stop at the low), avoiding limit orders which constitute a retest strategy.
- Set the stop loss at 10% of the average daily range (ATR) calculated over the last 14 days (e.g., if Nasdaq moves 300 points a day, the stop loss is 30 points).
- Exit strategy: No fixed profit target (no target at all). Exit either when the stop loss is hit or right before the market close.
- Limit to strictly one trade per day and skip stock market holidays.
- Backtested on Nasdaq futures (NQ) 1-minute data from January 2021 to September 2026, incorporating commissions and slippage ($15 per trip per contract).
- Strategy performance characteristics from backtest: ~81% of trades lose, maximum consecutive losing streak of 23 losses, max drawdown of $21,750 on a single contract, and experienced periods of about 8 months without making a new equity high.
- Comparison of exits: Fixed 0.5R, 1R, and 2R targets degrade overall profitability compared to holding without a target, because a vast majority of total strategy profits are driven by a very small number of outlier trending days (e.g., 10 trades making the majority of total R-multiples).

## Niyam
- [new/yes] Nasdaq 5-minute Opening Range Breakout without profit target using 10% of 14-day ATR stop-loss | entry: Place a stop order at the 5-minute opening range boundary (buy stop at high, sell stop at low) based on the first candle's close direction. | exit: Exit at stop loss or right before market close (no fixed target). | stop: 10% of the 14-day Average Daily Range (ATR).
