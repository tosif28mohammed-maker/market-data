# Master VWAP & MACD Strategy – 191% Profit Backtest!
स्रोत: transcript: Quant Tactics · https://www.youtube.com/watch?v=kh36Nv59H4Y · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Strategy runs on the 1-hour time frame using two indicators: Rolling VWAP (minimum window of 200 bars) and MACD.
- Long Entry Setup: 1. Price closes above the 200-bar rolling VWAP. 2. MACD line crosses over the signal line.
- Long Entry Execution: Enter on the next candle after both conditions line up.
- Long Stop Loss: Set at 2.5 times the ATR below the low of the signal candle.
- Long Take Profit: Set at a 3:1 reward-to-risk ratio.
- Short Entry Setup: 1. Price closes below the 200-bar rolling VWAP. 2. MACD line crosses below the signal line.
- Short Entry Execution: Enter on the next candle after both conditions line up.
- Short Stop Loss & Target: Same risk structure (2.5x ATR stop loss, 3:1 risk-to-risk ratio/target).
- Walk Forward Optimization: Uses in-sample data for hyperopt followed by one month of out-of-sample data, rolling the window forward to achieve 12 consecutive months of out-of-sample performance and reduce overfitting.

## Niyam
- [new/yes] Rolling VWAP (200 bars) and MACD crossover strategy on 1-hour timeframe with 2.5x ATR stop-loss and 3:1 reward-to-risk target | entry: Enter long when price closes above 200-bar rolling VWAP and MACD line crosses above the signal line | exit: Exit when take profit is hit at 3:1 reward-to-risk ratio | stop: 2.5 times the ATR below the low of the signal candle
