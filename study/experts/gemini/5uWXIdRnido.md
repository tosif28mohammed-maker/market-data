# Winning Mean Reversion RSI Trading Strategy for Forex
स्रोत: transcript: The Transparent Trader · https://www.youtube.com/watch?v=5uWXIdRnido · Gemini ने पढ़ा 2026-12-31 21:55 UTC

## Point-by-point
- Mean reversion strategy using RSI on the daily chart of GBP/USD forex pair.
- RSI settings: horizontal lines fixed at 25 (lower) and 75 (upper), while RSI length is optimized (standard length is 14, optimal found is 6).
- Buy entry rule: RSI must drop below 25 and then close back above 25. Enter long on the open of the next bar.
- Short entry rule: RSI must rise above 75 and then close back below 75. Enter short on the open of the next bar.
- Stop-loss: Fixed 300 pips (optimized/tested around 300-350 pips).
- Exit rule (First profitable close / Bailout with day delay): Maintain the trade for a minimum bar delay (optimized at 2 bars), then check the close of each bar. Exit if in profit on the close; otherwise, hold until the next bar/s or until stop-loss is hit.
- Trading costs: Included 4 pips round-trip costs per trade in the tests.
- Trade frequency: Averages 10 to 15 trades per year per asset/strategy.

## Niyam
- [new/yes] GBP/USD daily long setup: Enter when RSI(6) drops below 25 and then closes above 25, exit on first profitable close after a 2-day delay with a 300-pip stop loss | entry: Open of the next bar after RSI crosses back above 25 (having been below 25) | exit: First profitable close of the bar after a minimum 2-bar delay | stop: 300 pips fixed
- [new/yes] GBP/USD daily short setup: Enter when RSI(6) rises above 75 and then closes below 75, exit on first profitable close after a 2-day delay with a 300-pip stop loss | entry: Open of the next bar after RSI crosses back below 75 (having been above 75) | exit: First profitable close of the bar after a minimum 2-bar delay | stop: 300 pips fixed
