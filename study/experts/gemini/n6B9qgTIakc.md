# Why Linda Raschke Doesn't Always Use ATR Trailing Stops
स्रोत: transcript: NEOAI · https://www.youtube.com/watch?v=n6B9qgTIakc · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Linda Raschke's approach emphasizes testing different exit methods (fixed profit targets, volatility-based trailing stops, time-based exits) while keeping entry conditions identical.
- ATR measures the magnitude of price movement, not the direction of the market.
- For short price movements, a small target example of approximately 0.5 ATR can be tested.
- For developing trends, a larger target example of approximately 3 ATR can be tested, keeping in mind that wider targets require greater price travel and result in a lower percentage of trades reaching the target.
- A volatility-based trailing stop example of approximately 2.5 ATR from the highest price since entry (Highest Price - 2.5 * ATR for long positions) adjusts the protective exit level as the market moves favorably.
- Time-based exits close positions after a predetermined holding period (such as same day close, next day open/close, 7 days, or 10 days) when neither price-based exit has triggered, helping evaluate stagnant positions.
- Traders should distinguish between initial stop loss (maximum accepted loss), structural stop loss (breakdown of support/resistance/swing structure), and time stop.
- Trailing stops are estimated to be the optimal choice in approximately 15% of purely technical trades based on empirical observations from Raschke's interview.
- Exit rules should be compared systematically across a sample of identical buy signals by tracking win rate, average profit, average loss, expectancy, maximum drawdown, and trading costs (commissions and slippage), and validated on out-of-sample historical periods.

## Niyam
- [new/yes] For short-term setups, test a profit target set at entry price plus 0.5 multiplied by the ATR. | entry: at market or specific setup | exit: entry price + (0.5 * ATR) | stop: predefined initial stop
- [new/yes] For trend-following setups, test a profit target set at entry price plus 3.0 multiplied by the ATR. | entry: at market or trend entry setup | exit: entry price + (3.0 * ATR) | stop: predefined initial stop
- [new/yes] For long positions using a volatility-based trailing stop, calculate the stop level as the highest price reached since entry minus 2.5 multiplied by the ATR. | entry: long position entry | exit: exit when price crosses below (Highest Price since entry - 2.5 * ATR) | stop: Highest Price - (2.5 * ATR)
- [new/yes] Implement a time-based exit to close positions if neither profit target nor stop loss is triggered after a predetermined holding period (such as 3, 7, or 10 trading days, or specific session closes/opens). | entry: at trade entry | exit: close position at the end of the predefined holding period if target/stop not met | stop: standard stop loss
