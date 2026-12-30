# 112: Intraday Daytrading with Stefano Serafini
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=2dN8TUlCb_4 · Gemini ने पढ़ा 2026-12-30 03:09 UTC

## Point-by-point
- Intraday systems are preferred over daily systems due to higher sample size (1,000 trades vs 250 trades in 10 years), which provides better statistical significance.
- Avoid overnight risk by using intraday systems where positions are held for less than 24 hours, ideally closing before the next major market session begins.
- Use time-based exits (specific hours or number of bars) instead of trailing stops to avoid platform execution errors.
- Market sessions (Asian, European, US) have distinct movement patterns; analyze and trade based on these specific time windows.
- Portfolio management: Select strategies that have shown good performance in live trading (not just backtest) and have low correlation with each other to avoid simultaneous drawdowns.
- Re-evaluate portfolio every two months: Keep strategies that are in an 'upward momentum' phase and stop those in drawdown.
- Use 'Fixed Ratio' money management: Increase contract size only for strategies that are currently performing well.
- Avoid pure reversal/counter-trend systems as they often carry large, unpredictable stop-losses; prefer trend-following (breakout) systems.
- Robustness testing: Test a strategy on a highly correlated market (e.g., if a strategy works on Gold, it should ideally work on Platinum) to avoid over-fitting.

## Niyam
- [new/yes] Portfolio re-evaluation every 2 months: Stop strategies in drawdown, keep/scale those in upward momentum. | entry: N/A | exit: Stop strategies currently in drawdown | stop: N/A
- [new/yes] Cross-market robustness test: Strategy must work on highly correlated assets (e.g., Gold and Platinum). | entry: N/A | exit: N/A | stop: N/A
- [new/yes] Avoid reversal systems; prefer trend-following/breakout systems. | entry: Breakout | exit: Time-based or fixed target | stop: Fixed stop
