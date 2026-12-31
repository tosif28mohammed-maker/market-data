# I Trained a Neural Network to Trade Like Tori Trades
स्रोत: transcript: QuantZ Vision · https://www.youtube.com/watch?v=fkpGmm6rXFM · Gemini ने पढ़ा 2026-12-31 18:15 UTC

## Point-by-point
- Trend line breakout strategy uses 4-hour candles across 9 futures markets (4 stock indices, 3 currencies, gold, and crude oil) trading 1 contract per market.
- Long entry condition: Price closes above the upper trend line, where trend lines are drawn connecting previous highs and lows.
- Exit condition: Price closes below the lower trend line (which acts as a trailing stop that moves up as new lows form).
- Short entry and exit conditions are the exact reverse of the long setup.
- Algorithm trend line selection rule: When multiple trend lines exist, pick the one closest to the previous candle's close.
- Adding a trend filter (Only taking longs if yesterday's close is above the 50-day moving average, and shorts below) cut trades in half and resulted in a net loss.
- Requiring a minimum of 3 trend line touches (instead of 2) significantly improved performance: reduced trade frequency, kept 88% profit, dropped maximum drawdown by 70%, and nearly doubled the Sharpe ratio.
- Reaction quality filter using a machine learning model: Predict probability of a strong reaction based on candle size, wick, trading volume, and approach; do not trade if the average probability across touches is below 50%.

## Niyam
- [new/yes] Go long on 4-hour chart when price closes above the upper trend line, provided the trend line has at least 3 touches and the ML-predicted average reaction probability is 50% or higher. | entry: Close above upper trend line | exit: Close below lower trend line | stop: Trailing stop via lower trend line moving up with new lows
- [new/yes] Go short on 4-hour chart when price closes below the lower trend line, provided the trend line has at least 3 touches and the ML-predicted average reaction probability is 50% or higher. | entry: Close below lower trend line | exit: Close above upper trend line | stop: Trailing stop via upper trend line moving down with new highs
