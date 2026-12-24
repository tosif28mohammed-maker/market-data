# A Profitable RSI Mean Reversion Trading Strategy - Part 2
स्रोत: transcript: Mark Ursell · https://www.youtube.com/watch?v=8cu4LuNH7Xs · Gemini ने पढ़ा 2026-12-24 02:58 UTC

## Point-by-point
- Short-term RSI mean reversion strategy inspired by Larry Connors' work, utilizing daily timeframe and SPY ETF historical data.
- Using a Chandelier-type trailing stop over 50 days increases winning trades to ~80% while reducing drawdown significantly (from 55% to 10%), though annual growth matches the market.
- Increasing RSI periods or making RSI entry thresholds stricter results in fewer trades (trade quantity vs quality tradeoff) but generally higher win percentages.
- Testing overnight risk by waiting for the next morning's market open to trade (instead of entering at close on the RSI signal) still yields good long-term returns, though slightly lower profitability than close-of-day entry.
- Filtering to trade only when the next morning opens lower than the previous close results in fewer trades, lower total profit, but a higher profit factor and a strong win percentage.
- Executing mean reversion trades on Friday lows (buying into Friday sell-offs / weekend risk) generally maintains a good profit factor and net profit, with rare exceptions like 2015.

## Niyam
- [new/yes] Use a Chandelier-type trailing stop set to 50 days for short-term RSI mean reversion strategies to achieve high win rates (~80%) and lower drawdowns (around 10%) | entry: RSI mean reversion entry signal | exit: Trailing stop exit or time-based exit | stop: 50-day Chandelier trailing stop
- [new/yes] Wait for the next morning's market open to execute a trade after receiving a closing RSI signal, or specifically trade when the market opens lower than the previous close to capture fear-driven entries | entry: Next day market open following a close RSI signal, especially if opening lower than previous close | exit: 10-day time exit or stop loss / target | stop: ATR multiple or trailing stop
- [new/yes] Execute mean reversion buy trades on Friday lows when the market experiences weekend-risk sell-offs | entry: Buy at the lower levels reached on Friday | exit: Standard strategy exit rules | stop: Trailing stop or ATR stop
