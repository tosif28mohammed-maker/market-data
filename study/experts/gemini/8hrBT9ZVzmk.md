# EMA 9 + EMA 21 + VWAP Strategy | 5 Minute Intraday Trading Strategy for Nifty & Stocks
स्रोत: transcript: Market Udaan · https://www.youtube.com/watch?v=8hrBT9ZVzmk · Gemini ने पढ़ा 2026-12-21 11:38 UTC

## Point-by-point
- Chart Setup: Use 5-minute timeframe on TradingView for Nifty, Bank Nifty, or liquid equity stocks.
- Indicator 1: Exponential Moving Average (EMA) Length 9, colored Green with increased thickness.
- Indicator 2: Exponential Moving Average (EMA) Length 21, colored Red with increased thickness.
- Indicator 3: Volume Weighted Average Price (VWAP), upper/lower bands disabled, colored Blue with increased thickness.
- Indicator 4: Volume bars placed at the bottom of the chart.
- Buy Logic: Capture trend and momentum when price is above VWAP, above 9 EMA, and above 21 EMA.
- Sell Logic: Capture trend and momentum when price is below VWAP, below 9 EMA, and below 21 EMA.
- Buy Setup Conditions: 1. Price/candle above VWAP. 2. 9 EMA above 21 EMA. 3. Both EMAs pointing upwards. 4. Price pulls back to touch or near 9 EMA or 21 EMA. 5. Bullish candle closes with body size >= 50% and higher than previous candle high. 6. Entry taken when next candle breaks the high of the signal candle (no running candle entry).
- Buy Stop-Loss: Placed 1 tick below the swing low of the pull-back candle.
- Buy/Sell Target: Minimum risk-reward ratio of 1:2.
- Sell Setup Conditions: 1. Price/candle below VWAP. 2. 9 EMA below 21 EMA. 3. Both EMAs pointing downwards. 4. Price pulls back to 9 EMA or 21 EMA and rejects downwards. 5. Bearish candle closes below previous low with body size >= 50%. 6. Entry taken when next candle breaks the low of the signal candle.
- Sell Stop-Loss: Placed 1 tick above the swing high of the pull-back candle.
- Cash Segment Usage: Apply on liquid stocks, observe buy/sell signals on stock charts, square off intraday.
- Options Segment Usage: Look for signals on Nifty or Bank Nifty index charts. Buy Call option on buy signal, Put option on sell signal. Select liquid ATM or 1-strike ITM options after checking bid-ask spread and liquidity. Exit option position when underlying index stop-loss is hit.
- Risk Management Rule 1: Risk maximum 0.5% of total trading capital per trade.
- Risk Management Rule 2: Maximum daily loss capped at 1% of capital (e.g., Rs 1000 on Rs 1 Lakh capital).
- Risk Management Rule 3: Take a maximum of 3 trades per day.
- Risk Management Rule 4: Stop trading for the day if first 2 consecutive trades result in losses.
- Strategy Weaknesses: Gives false signals in sideways markets; sudden news or high volatility can trigger stop-losses quickly; risk increases if entry is taken when price is already far away from EMAs.

## Niyam
- [new/yes] 5-minute Intraday Buy Setup using 9 EMA, 21 EMA, VWAP and Volume on Nifty, Bank Nifty or liquid stocks when price is above VWAP and EMAs, pulls back, forms a bullish candle (body >= 50%), and breaks previous high. | entry: Buy when the next candle breaks the high of the bullish pull-back confirmation candle | exit: Minimum 1:2 risk-reward target | stop: 1 tick below the swing low of the pull-back
- [new/yes] 5-minute Intraday Sell Setup using 9 EMA, 21 EMA, VWAP and Volume on Nifty, Bank Nifty or liquid stocks when price is below VWAP and EMAs, pulls back, forms a bearish candle (body >= 50%), and breaks previous low. | entry: Sell/Short when the next candle breaks the low of the bearish pull-back confirmation candle | exit: Minimum 1:2 risk-reward target | stop: 1 tick above the swing high of the pull-back
