# I Trained a Neural Network to Trade Like Tori Trades
स्रोत: transcript: QuantZ Vision · https://www.youtube.com/watch?v=fkpGmm6rXFM · Gemini ने पढ़ा 2026-12-31 16:37 UTC

## Point-by-point
- Tori Trades strategy uses a simple trend line breakout setup on 4-hour charts across futures markets (stock indices, currencies, gold, crude oil).
- Long entry condition: Price closes above the upper trend line. Exit condition: Price later closes below the lower trend line.
- Trailing exit mechanism: As the market moves up and creates new higher lows, the lower trend line (exit line) is moved up accordingly to lock in profits.
- Short entry and exit rules are the exact inverse of the long setup.
- Trend line selection rule for algorithms: When multiple trend lines exist on a chart, pick the one closest to the previous candle's close.
- Adding a trend filter (Only taking longs if yesterday's close is above the 50-day moving average, and shorts if below) significantly worsened the strategy's performance, resulting in a net loss.
- Requiring a minimum of three trend line touches (instead of two) for a valid trade setup drastically reduced the number of trades while improving drawdown and Sharpe ratio.
- Reaction quality filter: Using a machine learning model to predict strong reactions (assessing candle size, wick, trading volume, and approach) by averaging touch probabilities (requiring >= 50% average) filtered out low-quality trend lines.

## Niyam
- [new/yes] Enter long when price closes above the upper trend line on a 4-hour chart, using the nearest lower trend line as the trailing exit. | entry: Price closes above the upper trend line | exit: Price closes below the lower trend line | stop: Dynamic lower trend line (trailing exit based on new lows)
- [new/yes] Require a minimum of three confirmed trend line touches before allowing a trend line breakout trade entry. | entry: Breakout after 3 or more touches | exit: Trailing trend line close | stop: Dynamic trend line
- [new/yes] Filter trend line trades using a machine learning model that predicts strong price reaction probability (>= 50% average probability across touches based on candle size, wick, volume, and approach). | entry: Breakout of filtered trend line | exit: Trailing trend line close | stop: Dynamic trend line
