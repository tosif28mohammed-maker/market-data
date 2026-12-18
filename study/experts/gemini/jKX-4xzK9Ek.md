# Intraday Trading Strategy using Global Market Bias, Advance-Decline Breadth, Volume, and EMA/SuperTrend Crossovers
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=jKX-4xzK9Ek · Gemini ने पढ़ा 2026-12-18 15:11 UTC

## Point-by-point
- Global Market Correlation: Check global indices (US, Asian markets) before market open to establish a directional bias (bullish/bearish/sideways). Around 70% of the time, Nifty opens in the same direction as previous US/global movement.
- First-Hour Settlement: Let the market open at 9:15 AM and settle until 10:15 AM to avoid initial high volatility and irregular movements; execute strategies starting at 10:15 AM.
- Advance-Decline Breadth Check: At 10:15 AM, check NSE market statistics for advances versus declines. If advances significantly exceed declines and Nifty is up, broad market participation confirms a bullish bias.
- Screener Volume & Price Filter: Use a stock screener at 10:15 AM to filter stocks with volume > 7,00,000 and price percentage change between 1% and 1.5% to capture strong stocks that are not yet exhausted.
- ATM Strike Selection for Options: Trade At-The-Money (ATM) strikes for intraday option buying because delta works favorably in directional moves.
- EMA Crossover Setup: On 15-minute charts (or 5-minute), use a 9 EMA and 21 EMA crossover. A bullish signal occurs when the 9 EMA crosses above the 21 EMA from below, combined with SuperTrend rising and staying green.
- SuperTrend and Candlestick Confirmation: Require SuperTrend to be rising/green and wait for a pullback consisting of 2-3 opposing candles (e.g., red candles in an uptrend) before entering on the breakout of the pullback high.
- Stop-Loss and Risk Management: Set stop-loss at the low of the pullback candlestick pattern or entry candle low, maintaining a minimum risk-reward ratio of 1:1 up to 1:2, and risking a fixed portion of capital (e.g., risking 20 points with calculated position sizing).

## Niyam
- [new/yes] Go long on Nifty/stocks on 15-minute charts when 9 EMA crosses above 21 EMA from below, SuperTrend is rising/green, and entry is taken on a pullback breakout after 2-3 red candles. | entry: Break of the high of the pullback candle after a bullish EMA crossover and SuperTrend confirmation | exit: Target based on 1:1 to 1:2 risk-reward ratio | stop: Low of the pullback candlestick pattern or entry candle low
- [new/yes] Go short on Nifty/stocks on 15-minute charts when 9 EMA crosses below 21 EMA from above, SuperTrend is falling/red, and entry is taken on a pullback breakout after 2-3 green candles. | entry: Break of the low of the pullback candle after a bearish EMA crossover and SuperTrend confirmation | exit: Target based on 1:1 to 1:2 risk-reward ratio | stop: High of the pullback candlestick pattern or entry candle high
- [new/yes] Filter intraday stocks at 10:15 AM using a screener requiring volume > 700,000 and day price percentage change between 1% and 1.5% for long setups. | entry: Select stocks matching volume and price change criteria | exit: Intraday exit | stop: N/A
