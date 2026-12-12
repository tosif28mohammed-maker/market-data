# Trading statistical edges in crypto
स्रोत: transcript: Better System Trader · https://www.youtube.com/watch?v=rmGUi91d4kc · Gemini ने पढ़ा 2026-12-12 11:07 UTC

## Point-by-point
- Crypto markets are highly decentralized; focus data collection on the most liquid futures and spot exchanges (e.g., Binance, FTX) to get a representative price.
- Data history: Use data from 2017 onwards, as this marks the shift from spot-based liquidity to futures/perpetual swaps, which defines modern price behavior.
- Liquidity filter: Avoid coins where a $20k-$50k order moves the price by a few percentage points. Use volume-to-price-impact metrics rather than just order book volume.
- Momentum/Trend Following: Buying begets buying. Simple strategies like moving averages or Donchian channel breakouts remain effective.
- Time-of-day effect: Midnight UTC is the highest volume hour of the day; useful for scalping inefficiencies.
- Volatility/Liquidation: Crypto is prone to 'liquidation cascades' where forced selling causes price wicks. Set generous slippage assumptions in backtests.
- Risk Management: Do not keep all capital on one exchange. Use leverage to maintain smaller account balances on exchanges while keeping the rest in cold storage.
- Performance Metric: Use Sharpe Ratio as the primary metric; it is highly correlated with risk-adjusted returns and path-dependent drawdown tolerance.
- Fractal Analysis: Use machine learning to compare the last 30 days of price action with historical patterns to identify potential market tops or bottoms.

## Niyam
- [new/yes] 3-day range breakout: If a daily bar's high is < 3-day high and low is > 3-day low, set breakout orders at the 3-day high/low. | entry: Breakout of 3-day high/low | exit: Not specified | stop: Not specified
- [new/yes] Midnight UTC volume spike: Trade inefficiencies during the first hour after midnight UTC due to high automated rebalancing flow. | entry: Midnight UTC | exit: End of session | stop: Not specified
- [new/no] Sector rotation: Identify hot themes (e.g., NFTs, DeFi, Gaming) via social media/sentiment and rotate capital into tokens exposed to those themes. | entry: Sector momentum | exit: Trend exhaustion | stop: Not specified
