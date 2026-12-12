# 200-Day Moving Average (DMA) Backtest Analysis
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=MLKUpGE2FGk · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- The 200-DMA is a lagging indicator that reacts after price movements have occurred.
- In a 10-year backtest (2016-2025) on Nifty 50, a 'Continuous Long' strategy outperformed 'Long/Cash' and 'Long/Synthetic Short' models.
- The 'Long/Synthetic Short' strategy (shorting below 200-DMA) was the weakest, as daily inverse compounding and path dependency often lead to poor results in trending markets.
- The 'Long/Cash' strategy reduced maximum drawdown compared to 'Continuous Long' but also sacrificed significant total returns.
- The indicator is prone to 'whipsaws' in sideways markets, where price crosses the 200-DMA frequently, leading to unnecessary state changes and potential costs.
- The effectiveness of the 200-DMA depends heavily on the trader's objective (e.g., maximizing terminal value vs. minimizing drawdown) and the specific market regime.

## Niyam
- [known/yes] If Nifty 50 closes above 200-DMA, maintain long exposure; if it closes at or below 200-DMA, shift to cash. | entry: Next session open after a close above 200-DMA | exit: Next session open after a close at or below 200-DMA | stop: N/A
- [known/yes] If Nifty 50 closes below 200-DMA, take a synthetic short position. | entry: Next session open after a close below 200-DMA | exit: Next session open after a close above 200-DMA | stop: N/A
