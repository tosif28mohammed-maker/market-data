# I Rebuilt a 69% Win Rate Gold Strategy From a YouTube Video
स्रोत: transcript: BryanGeekTests · https://www.youtube.com/watch?v=VK-zacZymQQ · Gemini ने पढ़ा 2026-12-23 23:22 UTC

## Point-by-point
- Gold daily candle strategy using 5 signals: moving average stack, stochastic RSI, volume flow indicator, average daily range (ADR) trailing line, and support/resistance.
- Entry condition: When 3 out of 5 signals agree, buy or sell at the next morning's open.
- Stop-loss and Target: Stop-loss is set on the ADR trailing line, and the target is set at the same distance away from the entry (1:1 risk-reward based distance).
- Execution nuance: Using simulated daily close stops (where stop/target is checked on daily candle and filled at next open) vs real stop/limit orders on intraday/minute prices significantly impacts strategy performance and prevents outlier slippage.

## Niyam
- [new/yes] Trade gold daily candles by entering long or short at the next open when at least 3 out of 5 signals (MA stack, stochastic RSI, volume flow, ADR trailing line, support/resistance) agree | entry: Next open when 3 of 5 signals agree | exit: At target (same distance as risk) or stop-loss | stop: Trailing line built from Average Daily Range (ADR)
