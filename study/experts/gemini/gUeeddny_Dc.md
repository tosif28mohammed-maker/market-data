# Improving Larry Connors 2-Period RSI Strategy Without Coding!
स्रोत: transcript: Algorithmic Trading With Jeff Swanson · https://www.youtube.com/watch?v=gUeeddny_Dc · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Larry Connors 2-period RSI baseline strategy: Go long when close > 200 SMA AND 2-period RSI < 20; exit when 2-period RSI > 70. No stop-loss.
- First optimization step: Strip out the 200 SMA regime filter and data-mine a replacement filter using Build Alpha.
- New entry filter found via data mining: Value close indicator where 3 bars ago close < 4 bars ago close (looking for short-term weakness), combined with 2-period RSI < 20.
- Second optimization step: Data-mine a new exit signal, keeping the new entry filter fixed. Exit rule found: 50 SMA < 200 SMA.
- Behavior of 50 SMA < 200 SMA exit: In a bear market (50 SMA below 200 SMA), trades exit very quickly (often 1 bar). In a bull market, trades can be held for many days or weeks, letting profits run.
- Third optimization step: Combine entry filter search, exit filter search, and ATR stop-loss search simultaneously.
- Final optimized strategy rules: Enter long on Monday, Tuesday, or Wednesday ONLY IF 2-period RSI < 20; Exit when daily close < 200 EMA; Stop-loss set at 2x ATR.

## Niyam
- [known/yes] Larry Connors Baseline: Long when Close > 200 SMA and 2-period RSI < 20, Exit when 2-period RSI > 70 | entry: Close > 200 SMA AND 2-period RSI < 20 | exit: 2-period RSI > 70 | stop: Number nahi diya
- [new/yes] Data-mined Entry Filter: 3 bars ago close < 4 bars ago close AND 2-period RSI < 20 | entry: 3 bars ago close < 4 bars ago close AND 2-period RSI < 20 | exit: 2-period RSI > 70 | stop: Number nahi diya
- [new/yes] Dynamic Exit Filter: Exit when 50 SMA < 200 SMA | entry: Number nahi diya | exit: 50 SMA < 200 SMA | stop: Number nahi diya
- [new/yes] Fully Optimized Strategy: Enter on Monday, Tuesday, or Wednesday when 2-period RSI < 20; Exit when Close < 200 EMA; Stop-loss at 2 ATR | entry: Day of week is Monday, Tuesday, or Wednesday AND 2-period RSI < 20 | exit: Close < 200 EMA | stop: 2 ATR
