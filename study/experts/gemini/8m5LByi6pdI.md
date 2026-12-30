# EMA 21 Breakout Strategy with Automated Indicator
स्रोत: transcript: HOLD with Priyank · https://www.youtube.com/watch?v=8m5LByi6pdI · Gemini ने पढ़ा 2026-12-30 04:32 UTC

## Point-by-point
- Strategy uses 21-period Exponential Moving Average (EMA) to identify trend direction.
- Entry Setup: Price must break the 21 EMA (breakout), followed by a retest of the EMA, and then a move in the direction of the breakout.
- Entry Trigger: Enter when the price breaks the high (for long) or low (for short) of the candle where the 'Ready' signal appears after the retest.
- Stop-Loss: Placed at the low (for long) or high (for short) of the candle where the 'Ready' signal is triggered. This is typically a 1-2 candle stop-loss.
- Target: Minimum 1.5R (Risk-Reward). For trailing, book 60% at 1.5R and hold the remaining until the price closes on the opposite side of the 21 EMA.
- Timeframe: 5-minute chart is recommended for Indian markets.
- Position Sizing Formula: Position Size = Risk Amount / Stop-Loss Points. Risk per trade should be 1-2% of total capital.
- Risk Management: If risk is 2000 INR per trade, and stop-loss is 50 points, trade 40 units/contracts.
- Paper Trading: Recommended to perform 100 trades or 90 days of paper trading to validate the strategy before using real capital.

## Niyam
- [known/yes] Enter long when price breaks 21 EMA, retests, and breaks the high of the 'Ready' signal candle. | entry: Break of the high of the 'Ready' signal candle after retest | exit: 1.5R target or trail until price closes below 21 EMA | stop: Low of the 'Ready' signal candle
- [known/yes] Enter short when price breaks 21 EMA downwards, retests, and breaks the low of the 'Ready' signal candle. | entry: Break of the low of the 'Ready' signal candle after retest | exit: 1.5R target or trail until price closes above 21 EMA | stop: High of the 'Ready' signal candle
