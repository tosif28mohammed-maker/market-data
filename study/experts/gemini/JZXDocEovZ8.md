# Connors RSI Forex Reversal Strategy [Backtested 10 Years]
स्रोत: transcript: Trading Tact · https://www.youtube.com/watch?v=JZXDocEovZ8 · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Connors RSI is composed of three components: (1) 3-period RSI of prices, (2) 2-period RSI of the consecutive closing streak (higher/lower closes), and (3) Percent Rank of the 100-period price change magnitude, averaged together.
- Default parameters for Connors RSI: 3-period price RSI, 2-period streak RSI, and 100-period price change lookback.
- Connors RSI overbought level is 90 and oversold level is 10.
- Long Entry Setup: Connors RSI falls below 10 for at least 2 consecutive bars, AND current close is below the lowest low of the last 50 periods (50-period Donchian channel breakout using a shift of 2).
- Long Entry Execution: Place a limit order at the previous low, valid for 3 bars.
- Trade Management / Exit: Fixed 60-pip profit target and 60-pip stop loss.
- Asset & Timeframe tested: USDCAD on 15-minute timeframe over 10 years.

## Niyam
- [new/yes] Connors RSI 3-component formula calculation: average of 3-period price RSI, 2-period streak RSI, and 100-period price change percent rank | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Connors RSI long entry: Connors RSI < 10 for at least 2 consecutive bars and current close < lowest low over last 50 periods (50-period Donchian breakout with shift 2) | entry: Limit order at the previous low, valid for 3 bars | exit: 60-pip profit target | stop: 60-pip stop loss
