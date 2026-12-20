# I Backtested the EMA Crossover Strategy Over 20 Years... Here's What I Found
स्रोत: transcript: Chantelle - Lach Quant · https://www.youtube.com/watch?v=gizmOLa9R1w · Gemini ने पढ़ा 2026-12-20 21:50 UTC

## Point-by-point
- Classic 50 EMA and 200 EMA crossover strategy tested across 28 foreign exchange pairs on 4-hour and daily timeframes showed no reliable edge or positive return over 20 years of historical data.
- Adding a basic price confirmation filter (requiring price to close on the correct side of the moving average upon crossover) did not improve the performance of the EMA crossover strategy.
- Incorporating an Average True Range (ATR) volatility filter to allow trades only during periods of relatively high volatility resulted in a more stable equity curve and positive overall returns.
- Testing an ADX filter alongside the EMA crossover to trade only during strong existing trends did not yield significantly convincing improvements overall, though minor positive returns appeared in isolated currency groups.
- Triple EMA crossover strategies (using three different EMAs) failed to produce a reliable statistical edge in quantitative backtesting.

## Niyam
- [known/yes] Classic 50 EMA and 200 EMA Crossover strategy yields no edge over 20 years of forex data. | entry: Buy when 50 EMA crosses above 200 EMA | exit: Exit when opposite crossover occurs | stop: Not specified
- [new/yes] EMA Crossover with ATR Volatility Filter: Execute crossover trades only when market volatility measured by ATR is relatively high. | entry: Enter EMA crossover trade only during high ATR volatility periods | exit: Exit on opposite crossover | stop: Not specified
- [new/yes] EMA Crossover with ADX Filter: Execute crossover trades only when ADX indicates a strong trend. | entry: Enter EMA crossover when ADX filter confirms strong trend | exit: Exit on opposite crossover | stop: Not specified
