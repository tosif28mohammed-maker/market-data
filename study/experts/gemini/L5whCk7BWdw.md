# How to leverage market biases to improve strategy performance – Lawrence Chan
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=L5whCk7BWdw · Gemini ने पढ़ा 2026-12-26 19:30 UTC

## Point-by-point
- Atomic strategy: A strategy must be precise and atomic, knowing clearly when not to participate or when to stay out.
- Do not test strategies on a short 5-year data set, as it represents a single small cycle; instead, test across different market regimes like 2007-2008.
- Context integration: Always include market context in trading strategies (e.g., knowing if the market is in a strong weekly breakout or final stage of a bull market) to avoid counter-trend losses.
- Steve Nissen's 4-day high/low rule: If today's low is higher than the low of 4 days ago, the daily uptrend is intact.
- Non-Farm Payroll (NFP) bias: There is a strong bullish bias in the NFP week; blindly buying at the start of the week and exiting right before the NFP release on Friday morning yields high historical non-leveraged returns.
- News and Interest Rates: Economic reports no longer drive major moves unless they are tied to interest rates or 10-year US Treasury yields.
- Institutional benchmarks: Institutional managers and major funds look at 52-week closing highs or quarterly closes as key structural levels rather than 5-minute intraday noise.
- Simple moving averages: Two moving averages and a basic breakout system are sufficient; excessive optimization leads to curve-fitting and failure in live trading.
- Low liquidity / tight range filter: During low-volatility summer periods or low volume days (occurring roughly every 10 trading days), automated intraday strategies should be turned off.
- Inside day concept: An inside day represents indecision and can be used for breakout strategies, which work particularly well in currency and energy markets.
- Futures leverage control: Keeping leverage strictly limited in futures trading ensures survival and eventual consistency.
- Volatility breakout: Compression in price leads to volatility breakout due to trapped traders getting stopped out, making it one of the easiest biases to leverage.
- Gap filling dynamic: Approximately 80% of stock gaps (up or down) fill because market makers execute gaps due to high opening order flow and cover them later.
- Concept over numbers: Focus on trading concepts (like pullbacks or continuations) rather than over-optimizing specific numerical parameters (e.g., 20 vs 22 period moving averages).
- Separation of strategies: Keep long-term continuation and counter-trend strategies in separate boxes/rules to test their pure performance accurately.
- Momentum closing rule: Buying at the very end of the trading session when the chart continues to move upward at the close yields high win rates with limited risk.

## Niyam
- [new/partly] Non-Farm Payroll (NFP) week long bias: Buy at the start of the NFP week and exit before the Friday release time | entry: Start of the NFP week | exit: Before Friday NFP release time (approx 3:30 AM/release window) | stop: number nahi diya
- [new/yes] Steve Nissen 4-day low uptrend filter: Confirm daily uptrend if today's low is higher than the low of 4 days ago | entry: Long when daily uptrend is confirmed and avoiding long signals if running for 10+ consecutive days | exit: number nahi diya | stop: number nahi diya
- [new/yes] Inside day breakout strategy: Identify inside day for indecision and trade breakouts, particularly effective in currency and energy markets | entry: Break of the inside day high or low | exit: number nahi diya | stop: number nahi diya
- [new/yes] End-of-day momentum buying: Buy during the final hour of the session when price continues to move upward strongly | entry: Last hour of trading session if price is continuously moving upward | exit: End of session | stop: number nahi diya
- [new/partly] Low volume / tight range intraday filter: Stop trading automated intraday strategies when volume is extremely low or market is in a tight range (roughly every 10 trading days) | entry: Do not enter / turn off algorithms | exit: Square off / stay out | stop: number nahi diya
