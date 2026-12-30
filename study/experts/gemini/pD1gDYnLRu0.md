# I Built a BTC Strategy Using AI in CoinQuant [Full Backtest]
स्रोत: transcript: CodeTrading · https://www.youtube.com/watch?v=pD1gDYnLRu0 · Gemini ने पढ़ा 2026-12-30 03:09 UTC

## Point-by-point
- Regime Adaptive Strategy: Shifts between trending and ranging modes automatically based on ADX indicator values.
- Trend Mode Activation: When ADX length 14 on 1-hour timeframe is greater than 20, the market is in a trending state.
- Range Mode Activation: When ADX length 14 on 1-hour timeframe is below 16, the market is in a ranging state.
- No-Trade Zone: When ADX length 14 is between 16 and 20, the strategy stays out of trades due to uncertain market pace.
- Trending Market Long Entry Conditions (1-hour timeframe, Bitcoin/USDT): Closing price trading above Linear Regression Line length 50 (obtained from 4-hour timeframe); Linear Regression slope length 100 on 1-hour timeframe is greater than 0; ADX length 14 is greater than 20; price crosses below the lower Bollinger Band and then crosses back above the lower Bollinger Band; RSI-14 is greater than 20.
- Trending Market Exit Conditions: Take profit set at 5.5% distance and stop loss set at 1.5% distance for both long and short trades.
- Ranging Market Long Entry Conditions (1-hour timeframe, Bitcoin/USDT): ADX length 14 is below 16; closing price crosses above the lower Bollinger Band; RSI length 14 on 1-hour timeframe is less than 35 (oversold condition).
- Ranging Market Exit Conditions: Exit when the price retraces back to the middle Bollinger Band curve, with a stop loss maintained at 1.5%.

## Niyam
- [new/yes] Use ADX length 14 to switch market regime: ADX > 20 for trending mode, ADX < 16 for ranging mode, and 16-20 as a no-trade zone. | entry: ADX > 20 triggers trending rules; ADX < 16 triggers ranging rules | exit: Not applicable | stop: Not applicable
- [new/yes] Trending market long entry: 1-hour close above 4-hour linear regression line (length 50), 1-hour linear regression slope (length 100) > 0, ADX length 14 > 20, price crosses below and then above the lower Bollinger Band, and RSI-14 > 20. | entry: Price crosses above lower Bollinger Band after a pullback during an uptrend | exit: Take profit at 5.5% distance | stop: Stop loss at 1.5% distance
- [new/yes] Ranging market long entry: ADX length 14 < 16, 1-hour close crosses above the lower Bollinger Band, and RSI length 14 < 35. | entry: Price crosses above lower Bollinger Band when ADX < 16 and RSI < 35 | exit: Exit when price retraces back to the middle Bollinger Band curve | stop: Stop loss at 1.5% distance
