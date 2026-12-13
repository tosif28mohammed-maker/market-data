# How to Backtest a Trading Strategy (Step-by-Step Guide) | The Long & The Short Ep. 12
स्रोत: transcript: In The Money by Zerodha · https://www.youtube.com/watch?v=K31xH-6g9Vc · Gemini ने पढ़ा 2026-12-13 05:20 UTC

## Point-by-point
- Backtesting requires TradingView (for charting/data) and Claude AI (for coding Pine Script and analyzing trade logs).
- Always use 'Back-Adjusted' data for futures contracts in TradingView to account for price gaps during rollovers.
- When setting up a strategy in TradingView, ensure 'Bar Close' is selected for order execution to avoid look-ahead bias.
- For Indian futures, set the default order size and quantity to 1 (or specific lot size) in strategy properties.
- Use Claude AI to parse exported trade logs (CSV) to calculate custom performance metrics (win rate, drawdown, monthly P&L, streaks).
- TradingView limitations: No historical options data, no portfolio-level testing (single symbol only), and no built-in walk-forward analysis.
- Walk-forward analysis can be simulated by manually splitting data into in-sample and out-sample periods and testing them separately.

## Niyam
- [known/yes] Use back-adjusted data for all futures backtesting to eliminate price gaps caused by contract rollovers. | entry: N/A | exit: N/A | stop: N/A
- [known/yes] Execute trades on 'Bar Close' to ensure the signal is confirmed before order placement. | entry: At bar close | exit: At bar close | stop: N/A
