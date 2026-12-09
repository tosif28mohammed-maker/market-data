# Powerful Intraday Strategy with Proper Entry & Exit (Nifty & BankNifty) - VWAP RSI EMA Crossover
स्रोत: transcript: Trader Chitra · https://www.youtube.com/watch?v=BPF2RjINDeI · Gemini ने पढ़ा 2026-12-09 07:19 UTC

## Point-by-point
- Strategy uses 4 indicators on a 5-minute timeframe: VWAP (default calculation, line thickness adjusted), RSI (middle band 50 enabled, upper/lower bands unchecked), 5 EMA (red color, used for trailing profits and fastest moving average), and 13 EMA (green color).
- Long Entry Rules: Price must be above VWAP, 5 EMA and 13 EMA must give a bullish crossover (5 EMA crossing above 13 EMA), and RSI must be above 50. Entry is taken above the signal green candle, with the stop loss set at the low of that same green candle.
- Short Entry Rules: Price must be below VWAP, 5 EMA and 13 EMA must give a bearish crossover (5 EMA crossing below 13 EMA), and RSI must be below 50. Entry is taken below the signal red candle, with the stop loss set at the high of that same red candle.
- Exit & Profit Trailing Rules: Trail profits using the 5 EMA. For long trades, exit or book profits when a red candle closes below the 5 EMA. For short trades, exit or book profits when a green candle closes above the 5 EMA. Alternatively, book half position and trail remaining at cost-to-cost.
- Option Buying Application: The same setup can be applied to In-The-Money (ITM) option charts (e.g., BankNifty PE/CE options) using the identical 5-minute timeframe and indicator rules.

## Niyam
- [new/yes] 5-minute intraday long setup using VWAP, 5/13 EMA crossover, and RSI > 50 | entry: Buy above the high of the signal green candle when all conditions are met | exit: Exit/book profit when any red candle closes below the 5 EMA | stop: Low of the signal green candle
- [new/yes] 5-minute intraday short setup using VWAP, 5/13 EMA crossover, and RSI < 50 | entry: Sell below the low of the signal red candle when all conditions are met | exit: Exit/book profit when any green candle closes above the 5 EMA | stop: High of the signal red candle
