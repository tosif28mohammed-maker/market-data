# F&O Swing Trading Strategy: 10-Week Low Reversal with 2x ATR SL & 2-Week Low Trailing SL
स्रोत: transcript: Pro Trader Aakash · https://www.youtube.com/watch?v=3ReWTQwp6gI · Gemini ने पढ़ा 2026-11-30 21:34 UTC

## Point-by-point
- Strategy is designed for swing trading on F&O universe (~200 stocks) to ensure high liquidity for easy entry and exit.
- Filtration is done on a Weekly timeframe every Friday after market close (takes ~5-30 minutes).
- Filter Condition 1: Current week low is the lowest in the last 10 weeks, OR the combined lowest low of the last 2 weeks is the lowest in 10 weeks.
- Filter Condition 2: Weekly candlestick structure must be bullish (close price must be very near the high of the single week or combined 2 weeks).
- Entry Rule: Buy on Daily chart when price breaks above the signal week's High within a 2-week window. If entry is not triggered in 2 weeks, cancel signal.
- Vanilla Strategy Setup (Fixed SL/Target): Initial SL at fixed 5% below entry, Target fixed at 15% (1:3 RR). Backtest showed 2700% return, 30% win rate, avg hold 16.8 days.
- Optimized Strategy Setup (Dynamic SL & Open Target): Initial SL = Entry - (2 * Daily ATR(14) of Friday). Trailing SL = Previous 2 Weeks Low (trail upwards only). No fixed upper target (let profits run).
- Optimized Strategy Backtest Results (2015-2025): 5500% return in cash equity, 45% win rate, 1:3.2 risk-reward, avg hold 19 days.

## Niyam
- [new/yes] F&O Weekly 10-Week Low Reversal Swing Setup with 2x Daily ATR SL and 2-Week Low Trailing Stop-Loss | entry: Buy on Daily chart when price crosses above the High of the Weekly signal candle within 2 weeks of signal generation. | exit: Exit when price touches or breaks below Trailing SL (Previous 2 Weeks Low). No fixed target limit; ride the trend until trailing SL is hit. | stop: Initial SL = Entry Price - (2 * Daily ATR(14) measured on the Friday signal day). Trail SL to Previous 2 Weeks Low every week (move SL only upwards).
- [new/yes] Baseline F&O Weekly 10-Week Low Reversal Setup with Fixed 5% Stop-Loss and 15% Target | entry: Buy on Daily chart when price breaks above the High of the weekly signal candle within 2 weeks. | exit: Exit at Target = Entry Price + 15% (1.15 * Entry Price). | stop: Fixed Stop-Loss at 5% below entry price (0.95 * Entry Price).
- [new/yes] Swing Trading Universe Selection: Limit swing trade filtration strictly to F&O-listed stocks for liquidity and low execution slippage | entry: Filter candidate stocks only from the ~200 active F&O list. | exit: N/A | stop: N/A
