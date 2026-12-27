# How to Backtest a Trading Strategy in Python (Step-by-Step Quant Tutorial)
स्रोत: transcript: Code & Kapital · https://www.youtube.com/watch?v=csbUw3boCyQ · Gemini ने पढ़ा 2026-12-27 15:30 UTC

## Point-by-point
- Python me BT (Backtest) library ka upyog karke historical data par trading strategies (buy and hold, risk parity, aur combined) ko simulate aur evaluate kiya jata hai.
- Buy and Hold strategy ke liye: flow algo = run once, selection algo = select all, weighting algo = weight equally, aur rebalance algo = rebalance ka upyog hota hai.
- Risk Parity strategy ke liye: historical covariance matrix ke liye 6 mahine (6 * 20 days) ka lookback, run after days algo (lag ke sath), monthly rebalancing (run monthly), aur equal risk contribution weighting (weight ESC) ka upyog hota hai.
- Combined strategy ke liye: do sub-portfolios (jaise buy and hold aur risk parity) ko ek list me daal kar, unhe monthly rebalance aur equal weight (weight equally) kiya jata hai.
- Backtest results se annualized return, daily volatility, max drawdown, Sharpe ratio, aur winning percentage jaise risk-adjusted metrics nikaale ja sakte hain.

## Niyam
- [new/yes] Python BT library me buy and hold strategy ke liye run once, select all, aur weight equally algorithms ka upyog karein | entry: first day execution | exit: buy and hold | stop: number nahi diya
- [new/yes] Risk parity strategy ke liye 6 mahine (120 days) ka lookback period, monthly rebalancing, aur weight ESC (equal risk contribution) weighting algorithm ka upyog karein | entry: after 6 months wait / monthly rebalance date | exit: monthly rebalance | stop: number nahi diya
- [new/yes] Combined strategy ke liye buy and hold aur risk parity sub-portfolios ko mila kar monthly rebalance aur equal weight (50-50) assign karein | entry: strategy combination setup | exit: monthly rebalance | stop: number nahi diya
