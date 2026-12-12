# How to build Mean Reversion trading strategies
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=qQ84Ycu45YY · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- Brick-based or percentage-based charts can be used instead of standard time-based charts to remove noise and analyze market symmetry and mean reversion tendencies over long historical data periods.
- Analyzing consecutive brick pairs (e.g., long-long vs. long-short) across 28 forex pairs reveals that certain currency pairs exhibit strong mean-reversion characteristics (higher percentage of long-short reversals) while others behave close to random.
- Commodity currency pairs involving AUD, NZD, and CAD (such as AUD/CAD, AUD/NZD, NZD/CAD) show strong mean reversion tendencies (up to 58% reversal combinations over 10+ years), making them ideal candidates for mean-reversion strategies.
- Mean reversion entry logic relies on defining a 'fair price' using an Exponential Moving Average (EMA) and measuring the percentage distance or ATR distance between the current close price and the EMA value.
- When price exceeds a specific percentage or volatility (ATR) threshold away from the EMA fair price, enter a trade in the direction of the EMA (short if above, long if below).
- Optimal EMA periods for mean-reversion on hourly (H1) charts are longer-term periods (e.g., 50, 100, or 200); very short EMA periods (below 10) fail because the moving average follows price too closely and loses its fair-value characteristic.
- Take-profit for mean-reversion trades can be set as the fixed EMA value at the exact time of trade entry (constant take-profit target).
- Stop-losses for mean reversion strategies are typically placed at a distance between 2x and 3x the distance from entry to the take-profit target, resulting in a risk-reward ratio of less than 1:1 (compensated by a high win rate).
- Walk-forward optimization methodology with re-optimization frequency ranging from 2 weeks to 1 month helps adapt parameters (EMA period, threshold, stop-loss multiplier) to changing market volatility and regime conditions without excessive overfitting.
- Avoid over-filtering mean reversion systems (such as adding regression slope trend filters), as keeping the degree of freedom low (EMA period, entry threshold, stop-loss distance) preserves the predictive power of the model.

## Niyam
- [new/yes] Forex mean reversion entry on H1 using percentage distance from EMA with commodity currency pairs | entry: Enter short when price is above the 100 or 200 EMA by a threshold (e.g., 0.25%), or enter long when below by the same threshold. | exit: Exit at the fixed EMA value recorded at the exact time of trade entry. | stop: Set stop-loss at 2x to 3x the distance from entry to the take-profit target.
