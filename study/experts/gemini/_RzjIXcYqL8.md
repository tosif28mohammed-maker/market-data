# Intraday Trading: Vwap Trading Strategy
स्रोत: transcript: PCR Genie · https://www.youtube.com/watch?v=_RzjIXcYqL8 · Gemini ने पढ़ा 2026-12-22 23:25 UTC

## Point-by-point
- Traditional VWAP starts calculation from the first bar of the day and ends with the last bar of the day, automatically resetting every trading session.
- Anchored VWAP allows the user to select a specific starting bar or time period (e.g., 14 days) and is not restricted strictly to intraday charts.
- VWAP acts as a magnetic force on price, attracting price towards it and potentially repelling it once touched.
- Simple VWAP Strategy 1 (5-minute chart): Wait for a candle to cross VWAP from below; alert on that candle and enter a buy position when the next candle breaks the high of the crossover candle, targeting a minimum 1:1 risk-reward ratio.
- VWAP Pullback Strategy 2: Do not chase prices when they move too far away from VWAP. Wait for the price to retrace back to VWAP, drop down to a smaller time frame (such as 1-minute), look for a bullish chart pattern (like a W-pattern or neckline break), and enter the trade with a tight stop-loss.
- Avoid using VWAP during the first 30 minutes of the market opening (9:15 AM to 9:45 AM) and the last 30 minutes of the closing session to avoid high volatility and false signals.
- Professional VWAP + PCR Strategy 3: Combine VWAP with Put-Call Ratio (PCR) data. If PCR is greater than 1 (bullish), look exclusively for buy/call opportunities on dips near VWAP. If PCR is less than 1 (bearish), look exclusively for sell/put opportunities on rallies/rejections near VWAP.

## Niyam
- [new/yes] Simple VWAP Crossover Strategy: Buy when a 5-minute candle crosses above VWAP and the subsequent candle breaks its high. | entry: Next candle breaks the high of the VWAP crossover candle | exit: Minimum 1:1 target or trailing stop | stop: Low of the crossover candle
- [new/yes] VWAP Pullback Strategy: Enter on lower timeframe chart when price retraces to VWAP and forms a bullish continuation pattern. | entry: Neckline or pattern breakout after price retraces to VWAP | exit: Target based on risk-reward (1:3 to 1:5) | stop: Recent swing low/high of the reversal pattern
- [new/yes] VWAP Time Filter: Avoid taking trades based on VWAP during the first 30 minutes (9:15 AM to 9:45 AM) and last 30 minutes of the trading day. | entry: No entry before 9:45 AM | exit: Exit before market close | stop: Not applicable
- [new/yes] VWAP and PCR Confluence Strategy: Take long positions on VWAP dips only if PCR > 1; take short positions on VWAP rejections only if PCR < 1. | entry: At VWAP support/resistance confirmed by PCR direction | exit: Target based on trend continuation | stop: Recent swing high/low
