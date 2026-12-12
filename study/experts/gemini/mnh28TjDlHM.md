# Basket Approach IPO Trade
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=mnh28TjDlHM · Gemini ने पढ़ा 2026-12-12 01:44 UTC

## Point-by-point
- The strategy focuses on newly listed stocks (IPOs) to capture momentum.
- It uses a basket approach (10 stocks) to reduce volatility and risk associated with individual IPOs.
- The strategy is rule-based and requires no manual chart monitoring or stop-loss management.
- Rebalancing is done on a monthly basis.
- The strategy can be automated using Python/API, but can also be executed manually in 15 minutes a month.
- The core idea is to filter IPOs based on specific criteria, rank them, hold the top 10, and rebalance monthly.

## Niyam
- [new/yes] Filter IPOs: Listed within the last 100 days, daily volume > 15,000 shares, monthly volume > 7 lakh shares, market cap > 100 crores, 20-day average turnover > 20 crores. | entry: Buy top 10 ranked stocks as a basket on the first trading day of the month. | exit: Sell stocks that fall out of the top 10 ranking during monthly rebalancing. | stop: No stop loss used.
- [new/yes] Ranking: Score = Close / Highest price since listing. Rank stocks by score in descending order. | entry: Select top 10 stocks based on the ranking score. | exit: N/A | stop: N/A
