# 3 under-utilized techniques to build dramatically better trading strategies - Brian Miller
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=h0fSYKGW-08 · Gemini ने पढ़ा 2026-12-27 16:43 UTC

## Point-by-point
- Market classification approach: Break down market conditions into a minimum of 64 distinct classifications using multiple frequencies and types of analytics (moving averages, slope/angles, price expansion/contraction).
- Tailor distinct trading models specifically for each market classification rather than trying to force one model to work across all conditions.
- Trade frequency: Maintain a higher trade frequency to quickly identify whether a model or strategy is behaving correctly or incorrectly.
- Multiple entries strategy: Allow multiple entry points per position (e.g., up to 20-25 entries) using rules like percentage multipliers or close/open ratios to mitigate the randomness of initial entries.
- Order of strategy design: First design the initial entry logic for a specific market condition, then design the additional entry logic, and finally build the money management/allocation logic to work in unison.
- Value concepts approach: Focus on 'buying low and selling high' using reverting value or cyclical value rather than heavily relying on momentum or breakout concepts, especially for mean-reverting assets.
- Correlation analytics: Utilize correlation between the asset and a major index (like SPY or equally weighted RSP) as part of market classification or conditional statements.
- Strategy drawdown/cutoff threshold: Allow a loss or drawdown threshold up to 140% to 161% (below 200%) of how a model performed historically before cutting off or re-evaluating the strategy.

## Niyam
- [new/yes] Classify the market into at least 64 distinct environments using moving averages, momentum, expansion, and contraction metrics, and build separate models for each classification. | entry: Condition-specific entry logic based on the active market classification | exit: Classification-specific exit model or general condition exit overlay | stop: number nahi diya
- [new/yes] Deploy a multi-entry strategy allowing up to 20-25 entries per position, scaling position size incrementally or using price-ratio multipliers. | entry: Initial entry followed by additional entries when price moves against the position in a structured manner | exit: Model-specific exit targets or profit marks (e.g., $1600 profit mark for ES futures) | stop: number nahi diya
- [new/yes] Build mean-reverting value strategies for heavy mean-reverting assets by buying on downward price moves using open/close ratios rather than relying on momentum. | entry: Enter long on downward moves or when close is less than open based on ratio calculations | exit: Target based on value reversion or general condition exit | stop: number nahi diya
