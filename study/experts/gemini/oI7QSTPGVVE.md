# Iron Condor Strategy: 45 DTE Plan and Early Risk Management
स्रोत: transcript: Optionsmith · https://www.youtube.com/watch?v=oI7QSTPGVVE · Gemini ने पढ़ा 2026-12-27 22:33 UTC

## Point-by-point
- Execute 45 DTE (Days Till Expiration) Iron Condor options trading strategy to allow sufficient time for option premium decay and implied volatility relaxation.
- Select stocks or tickers where the current implied volatility (IV) is in the top third of its 6-month range using 1-day candles on a ThinkorSwim chart study.
- Place short strikes of the Iron Condor just outside the expected move range calculated by adding the prices of at-the-money put and call options expiring in approximately 41-45 days.
- Take profit early when the position reaches 45% to 50% of the maximum possible profit, which can sometimes occur within the first couple of days due to an IV crush.
- Aggressively cut losses and exit the Iron Condor trade as soon as the price moves to a point where one of the short options reaches a delta of 0.50 (or 50 after multiplying by 100), rather than waiting for a max loss or 50% loss of max loss.
- Use a software platform (such as Option Smith / Option Alpha) flagging system with a red hue alert triggered when any option in the position reaches a delta of 50 or higher, prompting manual review and closure to avoid automated stop orders that might get triggered prematurely by temporary IV spikes.

## Niyam
- [new/yes] Execute 45 DTE Iron Condor when stock's implied volatility is in the top third of its 6-month daily range, placing short strikes just outside the expected move. | entry: Sell Iron Condor with short strikes placed just outside the expected move (sum of ATM put and call prices) when IV is in the top 1/3 of the last 6 months. | exit: Exit to take profit when the position reaches 45% to 50% of maximum profit. | stop: Exit and take a loss when either short option reaches 50 delta (0.50 absolute delta).
