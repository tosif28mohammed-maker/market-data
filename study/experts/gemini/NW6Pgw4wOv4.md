# In-Sample vs Out-Of-Sample Analysis of Trading Strategies - Quantpedia Explains
स्रोत: transcript: Quantpedia · https://www.youtube.com/watch?v=NW6Pgw4wOv4 · Gemini ने पढ़ा 2026-12-12 11:07 UTC

## Point-by-point
- Trading strategies generally experience a performance decay in out-of-sample periods, with Sharpe ratios dropping on average by about 33% to 58% (roughly 43% to 44% decay observed across analyzed database strategies).
- Building a diversified portfolio of multiple trading strategies (with near-zero average correlation between individual strategies) significantly lowers overall portfolio volatility and mitigates individual strategy decay.
- Applying factor momentum or trend following overlays on top of a multi-strategy portfolio helps allocate risk budgets to outperforming strategies while cutting allocation to underperforming ones.

## Niyam
- [new/yes] Multi-strategy portfolio diversification and factor momentum overlay: Build an equally-weighted portfolio of multiple non-correlated trading strategies, and apply a trend-following or factor momentum overlay to dynamically allocate capital only to strategies performing exceptionally well relative to history while cutting risk budgets for underperforming ones. | entry: Allocate equally across a diverse basket of established trading strategies with near-zero inter-correlation, and overweight strategies exhibiting strong out-of-sample momentum. | exit: Exit or de-allocate capital from individual strategies within the portfolio when their out-of-sample performance or Sharpe ratio deteriorates significantly. | stop: number nahi diya
