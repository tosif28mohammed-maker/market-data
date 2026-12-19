# 20 EMA High Low Strategy: 3 Rules Se -24K → +46K (1 Saal Ka Test)
स्रोत: transcript: Market Gurukul By Varun · https://www.youtube.com/watch?v=a2zcKWS1A3I · Gemini ने पढ़ा 2026-12-19 15:43 UTC

## Point-by-point
- Setup: On a 5-minute timeframe chart, apply two Exponential Moving Averages (EMA), both with a length of 20. Set the source of the first EMA to 'High' (upper green line) and the second EMA to 'Low' (lower red line).
- Basic Entry/Exit Concept: Go long (Buy) when a candle closes above the green line (High EMA), and go short (Sell) when a candle closes below the red line (Low EMA). Stop-loss is placed at the opposite line. Exit long position if any candle closes below the red line.
- Rule 1 (Confirmation Candle): Do not take an entry immediately on the signal candle; wait for the next candle. For a buy, the next candle must also be green and close entirely above the green line. For a sell, it must be red and close below the red line.
- Rule 2 (Candle Body Strength): The confirmation (next) candle must be strong, meaning the candle's body must be at least 50% of the total candle length (from high to low). Ignore candles with long wicks and small bodies.
- Rule 3 (No Fixed Target): Do not use fixed target multiples (like 1:2 risk-reward); instead, hold the position until the exit condition is met (i.e., a candle closes past the opposite EMA line), allowing major trend moves to capture profits.
- Instrument restriction: Apply this strategy strictly on Nifty index; backtesting showed it performed negatively on Bank Nifty in 2024.
- Product restriction: Avoid running this strategy using futures (due to high transaction charges eating up profit) or blindly buying options without strict filtering, while option selling requires high margin and unlimited risk.
- Touch filter warning: Do not enter trades solely based on price touching the EMA band (touching occurs with roughly coin-flip accuracy), wait for proper candle closes and confirmation rules.

## Niyam
- [new/yes] Nifty 5-minute 20 EMA High-Low band breakout with confirmation and no fixed target | entry: Buy when a candle closes above the 20 High EMA and the immediate next candle is green and closes above the 20 High EMA with a body size >= 50% of total candle range. Sell on respective opposite conditions. | exit: Exit when a candle closes below the opposite EMA line (red line for longs, green line for shorts). Do not use fixed targets. | stop: Opposite EMA line (Low EMA for buy, High EMA for sell)
