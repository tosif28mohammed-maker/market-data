# He SOLVED Option Buying | ft. DD Nifty
स्रोत: transcript: Upsurge Club · https://www.youtube.com/watch?v=3yQu1sGcH2E · Gemini ने पढ़ा 2026-12-10 06:23 UTC

## Point-by-point
- Intraday Nifty/Sensex option buying strategy is built using a combination of multiple indicators on a 3-minute timeframe chart (Futures or Spot).
- Call Option Base & Strategy Setup: Supertrend (10,3) for trend identification/exit, RSI (14 period) with entry threshold >75 (overbought zone), Traditional Pivot Points with price above R1 resistance, Bollinger Band with period 20 and standard deviation 3.5, and Williams %R indicator with threshold above -10.
- Put Option Base & Strategy Setup: Supertrend (10,4), Bollinger Band (20, 3.0) with price below lower band, RSI (14 period) below 25, Traditional Pivot Points with price below S1 support, and ADX (14, 14) below 30.
- Stop-loss and Trailing rules for Call Option: 15% fixed stop-loss on premium with 15% positive trailing stop-loss step, exiting when candle closes below Supertrend.
- Stop-loss rules for Put Option: 20% fixed stop-loss on premium with no trailing, exiting when candle closes above Supertrend or by market close time (15:28).
- Portfolio construction rule: Combine 7 to 9 uncorrelated intraday strategies (mix of Call and Put strategies across Nifty and Sensex) to smooth out equity curves, lower maximum drawdown, and reduce consecutive losing months.

## Niyam
- [new/yes] Nifty/Sensex Intraday Call Option Buying Strategy: Enter CE when Supertrend is bullish, RSI > 75, price is above Pivot R1, price is above Upper Bollinger Band (20, 3.5), and Williams %R is > -10 on a 3-min chart. Exit on Supertrend reversal or 15% trailing stop-loss. | entry: Current 3-min candle closes above Upper Bollinger Band (20, 3.5) AND Supertrend (10,3) is green AND RSI(14) > 75 AND Williams %R > -10 AND Price > Pivot R1 | exit: Current 3-min candle closes below Supertrend (10,3) or hits stop-loss / end of day (15:28) | stop: 15% fixed stop-loss on option premium with 15% trailing
- [new/yes] Nifty/Sensex Intraday Put Option Buying Strategy: Enter PE when price is below Lower Bollinger Band (20, 3.0), RSI(14) < 25, price is below Pivot S1, Supertrend (10,4) is bearish, and ADX(14,14) < 30 on a 3-min chart after 09:20 AM. Exit on Supertrend reversal or 20% stop-loss. | entry: Time > 09:20 AM AND Current 3-min candle closes below Lower Bollinger Band (20, 3.0) AND RSI(14) < 25 AND Price < Pivot S1 AND Supertrend (10,4) is red AND ADX(14) < 30 | exit: Current 3-min candle closes above Supertrend (10,4) or hits stop-loss / end of day (15:28) | stop: 20% fixed stop-loss on option premium
