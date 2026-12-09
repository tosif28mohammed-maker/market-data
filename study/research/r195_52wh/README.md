# r195 — 52-week-high breakout (auto_test AI-8C6A46), deep check, 9 Dec 2026 night
The first auto_test run marked "close > 260-day high -> hold 10 days" as PASS. On a re-check it FAILS.
- With circuit-like days removed (close ≈ high, where a real buy at the close is not possible; see r193), there is no edge in any group (liquidity A/B, u1000, not-A/B, all), era (2003-12, 2013-20, 2021-26), lookback (120/260), hold (5/10/20/60) or entry (close/next open).
- Short-term the stock does slightly WORSE than other stocks: A/B, next-open entry, 5 days: edge -0.48%, t -3.7. 10 days: -0.65%, t -2.6. The 60-day mean is positive in some eras, but the median is negative (a few big winners only).
- Verdict: BEKAAR as a buy rule. Small "fade the fresh 52w high for 5 days" effect (≈0.5%) is below the cost of a futures short plus slippage. Kept only as an idea, not a trade.
Numbers: r195_summary.csv (code r195.py, ni_common panel, cost 0.25%, non-overlap, edge = vs all stocks same date).
