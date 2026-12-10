# I Backtested an ATR Strategy on Bitcoin — Here’s What Happened
स्रोत: transcript: Trading Uncovered Official · https://www.youtube.com/watch?v=r-0gpBTHAKo · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- ATR (Average True Range) length set to 14 periods on 1-hour chart to measure recent volatility.
- Candle range trigger threshold set to 1.5 times the 14-period ATR to identify unusually large candles.
- Long/Buy Entry Rule: When a candle's range is >= 1.5 * ATR and the candle closes higher than its open (green candle).
- Short/Sell Entry Rule: When a candle's range is >= 1.5 * ATR and the candle closes lower than its open (red candle).
- Stop-loss is placed at a distance of 1 ATR away from the entry price, dynamically adjusted based on current volatility.
- Take-profit target is placed at a distance of 2 ATR away from the entry price, dynamically adjusted based on volatility.
- Backtest parameters used: BTCUSD on 1-hour chart, starting capital $10,000, fixed position size 0.01 lots, tested from January 1 to September 1, 2026.

## Niyam
- [new/yes] 14-period ATR breakout strategy with 1.5x threshold, 1 ATR stop-loss, and 2 ATR target on 1-hour candles | entry: Buy if candle range >= 1.5 * 14-period ATR and close > open; Short if candle range >= 1.5 * 14-period ATR and close < open | exit: Exit when price reaches take-profit target at 2 ATR distance from entry | stop: Stop-loss set at 1 ATR distance from entry
