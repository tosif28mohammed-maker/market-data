# VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup
स्रोत: transcript: SAHI · https://www.youtube.com/watch?v=Hwq7wsAHjZo · Gemini ने पढ़ा 2026-12-15 16:19 UTC

## Point-by-point
- Setup: 5-minute timeframe chart with VWAP, 9 EMA (Yellow), and 21 EMA (Pink).
- Directional Bias: Use VWAP to determine the trend. Price above VWAP = Bullish, Price below VWAP = Bearish.
- Entry Trigger: 9 EMA crossing 21 EMA. Bullish crossover (9 EMA crosses above 21 EMA) only if price is above VWAP. Bearish crossover (9 EMA crosses below 21 EMA) only if price is below VWAP.
- Confirmation: Wait for the next candle to confirm the direction after the crossover before entering.
- Option Trading Filter: If trading Nifty options, the conditions (VWAP + EMA crossover) must be satisfied on both the underlying index chart and the specific option contract chart simultaneously.
- Avoidance Criteria: Do not trade if VWAP is flat (sideways market), if there are repeated EMA crossovers, or if the VWAP bias and EMA crossover direction are contradictory.
- Exit/Risk Management: Use a stop-loss placed slightly above/below the signal candle. The video suggests a 1:2 risk-reward ratio and mentions using a trailing stop-loss feature.

## Niyam
- [new/yes] Long entry when 9 EMA crosses above 21 EMA while price is above VWAP on 5-min chart | entry: After confirmation candle following EMA crossover | exit: 1:2 risk-reward or trailing stop-loss | stop: Slightly below the signal candle
- [new/yes] Short entry when 9 EMA crosses below 21 EMA while price is below VWAP on 5-min chart | entry: After confirmation candle following EMA crossover | exit: 1:2 risk-reward or trailing stop-loss | stop: Slightly above the signal candle
- [new/yes] Option scalping requires setup confirmation on both underlying and option chart | entry: When both charts satisfy VWAP + EMA crossover conditions | exit: Not specified | stop: Not specified
