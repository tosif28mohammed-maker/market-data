# I Tested Larry Connors' Famous RSI(2) Strategy on Nifty: The Win-Rate Trap
स्रोत: transcript: Proof Not Tips · https://www.youtube.com/watch?v=ehZvbatB-wc · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- Larry Connors RSI(2) Strategy setup: Buy when index price is above 200 DMA and 2-day RSI (RSI 2) drops below 10 (buy at close). Exit at close on the first day price closes above its 5-day moving average (5 DMA). Stop loss is not used.
- US Market Testing (SPY 1993-2024, 33 years): Strategy generated 76.6% win rate, 0.63% average profit per trade after 0.4% per side costs, and profit factor of 2.98, significantly outperforming 5,000 random entry backtest runs.
- India Market Testing (Nifty 2007-2024): Strategy took 154 trades, won 63.6%, but average profit per trade was only 0.26% after 0.5% per side futures cost. ₹1 invested grew to ₹1.46 vs ₹5.18 for Nifty Buy & Hold (pre-tax).
- Bank Nifty & Stock Failures: Bank Nifty strategy lost money after costs due to massive drawdowns from having no stop loss (e.g., Feb-March 2020 COVID crash caused a single 35.11% loss over 19 trading days). On 100 large Indian stocks (2021-2024), edge completely vanished when grouping correlated daily trades.
- High Win Rate Trap: Rapid mean-reversion exits (selling above 5 DMA) produce ~60% win rate even on completely random entries. The high win rate is a mathematical artifact of quick profit-taking rather than an entry edge.
- Execution & Slippage Sensitivity: Buying at next morning open instead of daily close causes Nifty profit per trade to disappear if round-trip costs and slippage reach 0.18% per side.

## Niyam
- [twist/yes] Larry Connors RSI(2) Indian Index Mean Reversion Setup: Buy Nifty/Sensex at close when price > 200 DMA and daily RSI(2) < 10; Exit at close when price > 5 DMA; No stop loss. | entry: Price > 200 DMA AND Daily RSI(2) < 10 (buy at market close) | exit: Daily close > 5-day SMA | stop: number nahi diya (disabled / no stop loss)
- [new/no] Win Rate Trap & Quick-Exit Bias: Avoid evaluating trading setups purely on high win rates when using fast mean-reversion exit rules (e.g., close above 5 DMA), as random entries yield ~60% win rates while carrying large unhedged tail-risk losses. | entry: Any entry signal compared against random baseline | exit: Daily close > 5-day MA | stop: number nahi diya
- [new/no] Cross-Market Quantitative Robustness Filter: Do not directly deploy US-proven quantitative strategies in Indian markets without local backtesting, tax adjustment, and execution slippage checks. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
