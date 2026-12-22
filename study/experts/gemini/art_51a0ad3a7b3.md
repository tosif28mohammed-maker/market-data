# We tested 21 common intraday rules on 134 days of data. On stocks, all of them lost after costs.
स्रोत: transcript: TradingQnA (article) · https://tradingqna.com/t/we-tested-21-common-intraday-rules-on-134-days-of-data-on-stocks-all-of-them-lost-after-costs/200297 · Gemini ने पढ़ा 2026-12-22 19:59 UTC

## Point-by-point
- Tested 21 well-known intraday rules (opening-range breakout, gap fade, momentum, VWAP pullbacks, Supertrend, moving-average crossovers) on 134 trading days of 1-minute data across 20 large stocks and 3 indices.
- Round-trip transaction cost (brokerage, taxes, slippage) set at 0.1% for backtesting.
- On individual stocks, every single one of the 21 rules lost money after costs, resulting in profit factors between 0.5 and 0.98 and win rates between 35% and 47%.
- The closest rule to break-even on stocks was morning momentum utilizing a wider move threshold of 0.8% to 1.2%.
- On indices, Supertrend configurations (14/5 and 20/5) were the only family of rules that approached a profit factor of 1.1.

## Niyam
- [new/yes] Test intraday rules on individual stocks incorporating a 0.1% round-trip cost for brokerage, taxes, and slippage | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Trade morning momentum on stocks using a wider move threshold of 0.8% to 1.2% to approach break-even after costs | entry: Morning move threshold 0.8% to 1.2% | exit: number nahi diya | stop: number nahi diya
- [new/yes] Trade index intraday using Supertrend settings (14/5 and 20/5) to target a profit factor near 1.1 | entry: Supertrend (14/5 or 20/5) signal | exit: number nahi diya | stop: number nahi diya
