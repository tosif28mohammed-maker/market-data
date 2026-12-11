# RSI 2 Strategy: Does It Actually Work? - Episode 3
स्रोत: transcript: 0xUnstuck · https://www.youtube.com/watch?v=np-oa321biI · Gemini ने पढ़ा 2026-12-11 11:51 UTC

## Point-by-point
- Larry Connors RSI-2 strategy backtested on crypto perpetual coins (January 2020 to October 2026).
- Trend Filter: 200-day simple moving average (SMA) of daily closes. Long only when price > 200 SMA, short only when price < 200 SMA.
- Long Entry: When 2-period RSI drops below 5 in an uptrend (Price > 200 SMA).
- Long Exit: When price closes above its 5-day simple moving average.
- Short Entry: When 2-period RSI rises above 95 in a downtrend (Price < 200 SMA).
- Short Exit: When price closes below its 5-day simple moving average.
- Stop Loss: None used by Larry Connors in this strategy because stops trigger right at the bottom/top during mean reversion.
- Position Sizing & Margins: Isolated margin, no leverage, capital divided into 10-12 equal slots, fractional trade allocation.
- Performance Findings: Long-only side made consistent profits (e.g., +$3,799 to +$4,992 depending on run configurations) with lower max drawdown (~20%) compared to buy-and-hold (~80%). Short-side failed completely due to severe short squeezes on fast-rising crypto assets, resulting in massive losses (-$4,546).
- Parameter Sensitivity: Loosening thresholds from 5/95 to 10/90 generated more signals (doubled trades) but weakened overall performance and profitability.

## Niyam
- [known/yes] Price > 200 SMA aur 2-period RSI < 5 hone par long entry karein, exit tab karein jab price 5-day SMA ke upar close ho, no stop loss | entry: Price > 200 SMA and 2-period RSI < 5 at daily close, enter on next open | exit: Price closes above 5-day SMA | stop: number nahi diya (no stop loss)
- [known/yes] Price < 200 SMA aur 2-period RSI > 95 hone par short entry karein, exit tab karein jab price 5-day SMA ke neeche close ho, no stop loss | entry: Price < 200 SMA and 2-period RSI > 95 at daily close, enter on next open | exit: Price closes below 5-day SMA | stop: number nahi diya (no stop loss)
