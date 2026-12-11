# I Backtested a Viral IFVG Trading Strategy — 315 Trades in 2026
स्रोत: transcript: VEYCX · https://www.youtube.com/watch?v=4dgi-_Lh8b0 · Gemini ने पढ़ा 2026-12-11 09:20 UTC

## Point-by-point
- Step 1: Wait for a liquidity sweep where price briefly trades beyond a previous high or low (such as yesterday's level, Asia session, or London session).
- Step 2: Look for a fair value gap (FVG), which is a price area left between candles after a fast move.
- Step 3: Wait for a strong candle to close back across that gap, forming the Inverse Fair Value Gap (IFVG); enter long/short mechanically on that candle's close.
- Step 4: Exit if price closes back through the gap; profit target is the next clear 15-minute high or low.
- Restriction: Allow no more than two trades per day.
- Prop firm challenge backtest parameters: $3,000 profit target, $2,000 trailing drawdown, 30-day limit, and approximately 79 NQ points initial risk per trade on one full-size NQ contract.

## Niyam
- [new/yes] IFVG (Inverse Fair Value Gap) Strategy: Enter when price sweeps liquidity beyond a prior session high/low, leaves an FVG, and a candle closes back across the gap; exit when price closes back through the gap, targeting the next 15-minute high/low with a maximum of 2 trades per day. | entry: Enter on the close of a strong candle crossing back through a Fair Value Gap (IFVG) following a liquidity sweep of a previous session or yesterday's high/low | exit: Exit if price closes back through the gap, or at the next clear 15-minute high or low (target) | stop: Initial risk measured based on gap / structure (approx 48-79 points depending on NQ volatility)
