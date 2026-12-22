# Pivot-based Directional Trading System
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=PDQUwegIKDg · Gemini ने पढ़ा 2026-12-22 00:55 UTC

## Point-by-point
- Use 5-minute timeframe for index (Nifty/BankNifty) and stocks.
- Indicator setup: Use 'CPR with Pivot Levels' (or standard pivots). Keep only R1, S1, Previous Day High (PDH), and Previous Day Low (PDL). Remove all other lines.
- Static levels: These levels are calculated based on the previous day's data and remain static throughout the trading day.
- Directional logic: If price is above R1/PDH, look for long trades. If price is below S1/PDL, look for short trades.
- Entry trigger: Wait for a pullback followed by a Bullish Engulfing candle (for longs) or Bearish Engulfing candle (for shorts).
- Stop-loss: Place slightly below/above the entry candle's low/high.
- Avoidance rule: If there is a very large gap-up or gap-down, avoid trading that day.
- Volatility filter: If the width between the pivot levels (R1/S1 or PDH/PDL) is very wide, the market is likely to be sideways; reduce quantity or avoid trading. If the width is narrow, the market is more likely to trend.
- Trade limit: Limit to a maximum of 30-40 trades per month to prevent overtrading.
- Options: Use only In-the-Money (ITM) options (minimum 100 points ITM). No ATM or OTM options. For stocks, use equity or futures only.

## Niyam
- [new/yes] Long entry when price is above R1/PDH and forms a Bullish Engulfing candle after a pullback | entry: Bullish Engulfing candle after a pullback | exit: 1:2 or 1:3 risk-reward; trail after 1:1 | stop: Below the entry candle
- [new/yes] Short entry when price is below S1/PDL and forms a Bearish Engulfing candle after a pullback | entry: Bearish Engulfing candle after a pullback | exit: 1:2 or 1:3 risk-reward; trail after 1:1 | stop: Above the entry candle
- [new/yes] Volatility filter based on pivot width | entry: N/A | exit: N/A | stop: N/A
