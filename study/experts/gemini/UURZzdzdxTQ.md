# 3 Index Trading Strategies (Backtest and Rules)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=UURZzdzdxTQ · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Commodities to Equity Ratio Rotation Strategy: Divide S&P Goldman Sachs Commodity Index by S&P 500 index to calculate the ratio. Use a short moving average (e.g., 21-day moving average mentioned or tested) to determine outperformance. Take long positions in the outperforming asset class (commodities vs equities).
- Growth vs Value Index Rotation Strategy: Rotate between value and growth index ETFs (such as iusv for value and iusg for growth) using a moving average crossover system to capture factor outperformance dynamically.
- Mean Reversion Index Trading Strategy for S&P 500 (SPY ETF): A simple mean-reversion rule set on SPY that stays invested only 35% of the time, achieving high historical returns with lower drawdown.

## Niyam
- [new/yes] Commodities to Equity Ratio Strategy: Calculate ratio of S&P GSCI (Commodity Index) to S&P 500, apply a short moving average (such as 21-day), and rotate capital into commodities when the ratio is rising or equities when falling. | entry: Enter long in commodities if commodity-to-equity ratio is above its short moving average; enter equities if below. | exit: Rotate upon moving average crossover of the ratio | stop: number nahi diya
- [new/yes] Growth vs Value Index Rotation Strategy: Rotate between Value ETF (iusv) and Growth ETF (iusg) using a moving average crossover system. | entry: Enter the outperforming index ETF (Value or Growth) based on moving average crossover signals. | exit: Switch to the alternative ETF on crossover signal reversal | stop: number nahi diya
