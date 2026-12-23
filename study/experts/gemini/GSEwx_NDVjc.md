# Swing Trading Strategy with Double Confirmation using Supertrend and RSI
स्रोत: transcript: Aseem Singhal · https://www.youtube.com/watch?v=GSEwx_NDVjc · Gemini ने पढ़ा 2026-12-23 02:59 UTC

## Point-by-point
- Strategy uses Daily timeframe for swing trading stocks or futures, holding for a few days.
- Indicator 1: Supertrend with settings Length = 10, Factor = 3.
- Indicator 2: RSI with length 14, modified upper band = 60, lower band = 40 (instead of default 70/30).
- Buy Entry Condition: Supertrend turns green AND RSI crosses above 60 within the first 2-3 candles of the Supertrend signal.
- Sell/Exit Condition: Supertrend turns red (or when RSI goes below 40 for short, though primarily exits on Supertrend turning red).
- Filter to avoid false signals / whipsaws: Skip short entries if RSI does not go below 40 when Supertrend turns red; skip buy entries if RSI does not cross above 60 when Supertrend turns green.

## Niyam
- [new/yes] Daily Supertrend (10,3) and RSI (14) with 60/40 bands double confirmation swing trading strategy for long entry | entry: Buy when Supertrend turns green and RSI (14) is above 60 within the first 2-3 candles | exit: Exit when Supertrend turns red | stop: number nahi diya
