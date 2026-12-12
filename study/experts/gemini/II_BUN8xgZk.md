# Trailing Stop-Loss Strategies using Custom Indicators and Parabolic SAR Parameters on Dhan Platform
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=II_BUN8xgZk · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- Smart investors let profits run and cut their losses short, while retail traders do the opposite by cutting winning trades early and riding losers.
- Trailing stop-loss indicators help capture major trends while managing exits effectively without manually moving stops to cost prematurely.
- Parabolic SAR default settings can be customized (e.g., changing start and increment parameters to 0.002) to better capture large trends and avoid early exits on normal pullbacks.
- Chande Kroll Stop indicator plots trailing stop-losses on both sides: blue line for uptrends and red line for downtrends, making it clear when the market is in a strong uptrend or downtrend.

## Niyam
- [new/yes] Parabolic SAR Custom Parameters for Trend Following: Set Parabolic SAR start and increment parameters to 0.002 to catch major trends and avoid premature exits on swing trades | entry: Buy when price confirms upward momentum above moving average or SAR flip | exit: Exit when price breaches the customized Parabolic SAR trailing stop level | stop: Parabolic SAR level calculated with start=0.002 and increment=0.002
- [new/yes] Chande Kroll Stop Dual-Line Trend Filter: Use Chande Kroll Stop indicator where blue line acts as trailing stop for uptrends and red line for downtrends, staying long only when price is above both lines | entry: Go long when price is above both Chande Kroll Stop lines (strong uptrend) | exit: Exit when price crosses below the blue trailing stop line in an uptrend | stop: Blue line in uptrend and red line in downtrend
