# 5 EMA Trading Strategy in Hindi | Entry, Stop Loss, Target
स्रोत: transcript: Market Udaan · https://www.youtube.com/watch?v=otgmsl7ksFo · Gemini ने पढ़ा 2026-12-26 18:16 UTC

## Point-by-point
- Sell Side Setup: Use a 5-minute time frame chart with a 5 EMA (Exponential Moving Average, Source: Close).
- Buy Side Setup: Use a 15-minute time frame chart with a 5 EMA (Source: Close).
- Sell Alert Condition: The entire candle must be completely above the 5 EMA line, meaning even the candle's low must not touch the EMA (it forms in the air).
- Buy Alert Condition: The entire candle must be completely below the 5 EMA line, meaning even the candle's high must not touch the EMA.
- Entry Rule (Sell): Wait for the alert candle to close. Enter a short position only when the subsequent candle breaks and closes below the low of the alert candle.
- Entry Rule (Buy): Wait for the alert candle to close. Enter a long position only when the subsequent candle breaks and closes above the high of the alert candle.
- Invalidation Rule: If the alert candle's low (for sell) or high (for buy) is not broken by the immediate next candle and instead the price touches the 5 EMA, the setup is cancelled.
- Stop-Loss (Sell): Placed slightly above the high of the alert candle.
- Stop-Loss (Buy): Placed slightly below the low of the alert candle.
- Target Rule: Minimum target must be at least 3 times the risk (1:3 risk-to-reward ratio). Do not exit early before hitting the stop-loss or target to maintain positive expectancy.
- Position Sizing Formula: Total Risk Amount (e.g., 1% of capital) divided by the risk per share (distance to stop-loss) equals the total quantity of shares to trade.
- Intraday Filter 1: Stop trading for the day if two consecutive stop-losses are hit.
- Intraday Filter 2: Do not take any new entries during the first 15 minutes of market opening.
- Intraday Filter 3: Align entries with major support or resistance levels.
- Intraday Filter 4: Avoid taking new intraday entries near the end of the trading session.

## Niyam
- [new/yes] Sell using 5-min chart when candle forms entirely above 5 EMA and next candle breaks its low, with SL at alert candle high and 1:3 target | entry: Next candle breaks and closes below the low of the alert candle | exit: At least 3x the risk amount (1:3 target) | stop: Slightly above the high of the alert candle
- [new/yes] Buy using 15-min chart when candle forms entirely below 5 EMA and next candle breaks its high, with SL at alert candle low and 1:3 target | entry: Next candle breaks and closes above the high of the alert candle | exit: At least 3x the risk amount (1:3 target) | stop: Slightly below the low of the alert candle
