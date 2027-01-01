# The Backtest Setting That Changed My Results by $13,000
स्रोत: transcript: Multi Strat Mark · https://www.youtube.com/watch?v=uL_gUbxfexo · Gemini ने पढ़ा 2027-01-01 03:24 UTC

## Point-by-point
- 1 DTE SPX put option selling strategy backtested from May 2022 onwards (Monday to Thursday entries only).
- Sell 10 delta put option (approximately 10% probability of index closing below it next day) approximately 10 minutes before market close.
- Test baseline without filters or stops first, then add elements (costs, stop-loss) one by one to isolate their exact impact.
- Incorporate realistic transaction costs and slippage (e.g., 10 cents per entry plus fees) into option backtests to avoid overestimating profitability.
- Use a stop-loss order to buy back the put if losses exceed a multiple of the initial premium collected (e.g., 5x initial premium).
- Run a full parameter grid of multiple stop-loss multipliers (from 2x to 10x) and strike distances instead of testing a single arbitrary number to find a robust plateau.
- Set the backtest engine to check stop conditions at the highest frequency possible (every second rather than once a minute) to match live trading reality and account for intraday price spikes.
- Split data into an in-sample optimization set and an out-of-sample holdout dataset to validate strategy robustness before live implementation.
- Continuously compare live trade fills and performance against backtested fills trade-by-trade before making any adjustments to the strategy.

## Niyam
- [new/yes] Sell an SPX 1 DTE 10-delta put option approximately 10 minutes before market close from Monday to Thursday without any directional filters | entry: Sell 10 delta put option ~10 minutes before market close | exit: Hold until expiry or exit via stop-loss | stop: Stop-loss at 5x initial premium collected
