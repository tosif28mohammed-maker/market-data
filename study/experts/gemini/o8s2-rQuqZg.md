# Does ICT Trading Actually Work? I Tested 3,057 Trades
स्रोत: transcript: Higher Quant · https://www.youtube.com/watch?v=o8s2-rQuqZg · Gemini ने पढ़ा 2026-12-25 15:54 UTC

## Point-by-point
- Back-tested 5 ICT strategies (Judas swing, Fair Value Gaps, Silver Bullet, Optimal Trade Entry, 2022 model) on nearly 5 years of 1-minute Nasdaq CFD data (3,057 simulated trades).
- Judas Swing: False breakout between 2:00 and 5:00 AM NY time (price pokes through the high/low reached between 8:00 PM and midnight and closes back inside). Sell/Buy at the open of the next candle, stop 2 points above/below the wick, target 2:1 risk-reward.
- Fair Value Gap (FVG) Strategy: Tested 5-minute chart with gaps at least 4 points wide between 8:30 and 11:00 AM, giving price up to 12 minutes to retrace to the middle.
- Morning Silver Bullet: Mark the high and low of the last hour between 10:00 and 11:00 AM, wait for a false break, look for a bullish/bearish FVG at least 2 points wide on the sweep candle or one of the next 4 candles, enter halfway into the gap with stop below/above the sweep, cancel all orders and close trades at 11:00 AM.
- Optimal Trade Entry (OTE): Draw Fibonacci from swing low to high, enter at 70.5% or 61.8% retracement after price closes above the high, stop just below the origin of the move.
- 2022 ICT Model: Look for shift in market structure (price trades under a low and rallies to close above a recent high with the breakout candle body bigger than 1.2x the average range of the last 14 candles). Filter buys above midnight Nasdaq open and sells below it. Enter at the middle of the FVG, with stop below the lowest price of the last 13 candles.

## Niyam
- [new/yes] Judas Swing strategy: Sell or buy on false breakout of the overnight high/low between 2:00 and 5:00 AM NY time | entry: Open of the next candle after false break of 8 PM-midnight high/low | exit: 2:1 risk-reward target | stop: 2 points above the wick (for short) or below the wick (for long)
- [new/yes] Morning Silver Bullet strategy: Enter on FVG after a sweep between 10:00 and 11:00 AM | entry: Halfway into the FVG (at least 2 points wide) appearing on the sweep candle or next 4 candles | exit: Cancel orders and close open trades strictly at 11:00 AM | stop: Below/above the sweep candle
- [new/yes] 2022 ICT Model strategy: Enter on FVG after market structure shift with volume/body filter relative to average range | entry: Middle of the FVG following a market structure shift | exit: Target based on risk-reward structure | stop: Below the lowest price of the last 13 candles
