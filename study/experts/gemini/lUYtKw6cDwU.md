# TradingView Backtesting: Why Your Backtest Doesn't Match Live Trading
स्रोत: transcript: Reamer Labs · https://www.youtube.com/watch?v=lUYtKw6cDwU · Gemini ने पढ़ा 2026-12-31 19:44 UTC

## Point-by-point
- A simple breakout strategy on Nasdaq 100 using 5-minute bars with equal stop and target, run with zero spread and zero slippage, yielded $3,090 over 5,806 trades with a win rate just over 50%, resulting in an average profit of only 53 cents per trade.
- A 2-point spread cost on the same trade amounts to almost $23 per trade, totaling about $133,000 of spread costs on a $50,000 account, which completely wipes out the low per-trade profit.
- Enabling transaction costs (spread or slippage individually, or both) in backtesting causes the strategy equity curve to plummet significantly, wiping out most of a small account because costs outweigh the marginal average trade profit.
- When a single bar's high reaches the target and its low reaches the stop simultaneously, standard backtests cannot determine which occurred first based solely on the higher-timeframe (e.g., 5-minute) bar.
- Inspecting lower-timeframe data (e.g., five 1-minute bars inside a 5-minute bar) resolves ambiguous simultaneous stop/target hits, changing final backtest profitability by tens of thousands of dollars depending on the internal sequence assumption.
- Gaps and slippage cause trade execution fills to deviate significantly from the theoretical stop or target price set in the backtest (e.g., stop at 24,201 filled at 24,179 due to price jumping past the level).

## Niyam
- [new/yes] Backtest intraday strategies on lower timeframes (such as 1-minute bars) to resolve ambiguous bars where both stop-loss and target are touched within a single higher timeframe (e.g., 5-minute) bar. | entry: Number nahi diya | exit: Target hit on lower timeframe sub-bar | stop: Stop-loss hit on lower timeframe sub-bar
- [new/yes] Account for real-world transaction costs (spread and slippage) in backtests by ensuring the average trade profit significantly exceeds the combined cost of spread and slippage per trade to avoid account depletion. | entry: Number nahi diya | exit: Number nahi diya | stop: Number nahi diya
