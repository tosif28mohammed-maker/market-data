# EMA 9 + EMA 21 + VWAP Strategy | 5 Minute Intraday Trading Strategy for Nifty & Stocks
स्रोत: transcript: Market Udaan · https://www.youtube.com/watch?v=8hrBT9ZVzmk · Gemini ने पढ़ा 2026-12-21 13:49 UTC

## Point-by-point
- Chart Setup: Use TradingView with a 5-minute timeframe on Nifty, Bank Nifty, or liquid equity stocks.
- Indicator 1: Exponential Moving Average (EMA) with length 9, green color, and increased thickness.
- Indicator 2: Exponential Moving Average (EMA) with length 21, red color, and increased thickness.
- Indicator 3: Volume Weighted Average Price (VWAP) with upper/lower bands disabled, color blue/yellow, and increased thickness.
- Indicator 4: Volume indicator placed at the bottom of the chart.
- Buy Logic/Trend + Momentum: Capture short-term momentum (EMA 9) and short-term trend (EMA 21) when price is above VWAP.
- Sell Logic/Trend + Momentum: Capture downside when price is below VWAP, EMA 9, and EMA 21.
- Buy Setup Conditions: 1. Price/candle is above VWAP. 2. EMA 9 is above EMA 21. 3. Both EMAs are pointing upwards. 4. Price pulls back to or touches EMA 9 or EMA 21. 5. Bullish candle closes above the previous candle's high with a body size of at least 50%. 6. Enter long when the next candle breaks above the previous candle's high (do not enter mid-candle).
- Buy Stop Loss & Target: Place stop loss 1 tick below the swing low of the pull-back. Target minimum 1:2 risk-reward.
- Sell Setup Conditions: 1. Price/candle is below VWAP. 2. EMA 9 is below EMA 21. 3. Both EMAs are pointing downwards. 4. Price pulls back to EMA 9 or EMA 21 and rejects downwards. 5. Bearish candle closes below the previous low with a body size of at least 50%. 6. Enter short when the next candle breaks below the low of the pullback candle.
- Sell Stop Loss & Target: Place stop loss 1 tick above the swing high of the pull-back. Target minimum 1:2 risk-reward.
- Cash Segment Implementation: Use only on liquid stocks, check buy/sell signals on the stock chart and square off intraday.
- Options Segment Implementation: Look at Nifty/Bank Nifty index charts for signals, take CE for buy signals and PE for sell signals using ATM or ITM liquid strikes after checking bid-ask spread and expiry date.
- Risk Management Rule 1: Risk a maximum of 0.5% of total capital per trade.
- Risk Management Rule 2: Maximum daily loss capped at 1% of capital.
- Risk Management Rule 3: Maximum 3 trades per day.
- Risk Management Rule 4: Stop trading for the day if 2 consecutive trades result in a loss.
- Strategy Weaknesses: Generates false signals in sideways markets, prone to stop-loss hits during high volatility/sudden news, and risk increases if entry is taken when price is already far away from EMAs.

## Niyam
- [new/yes] 5-minute intraday buy strategy using EMA 9, EMA 21, VWAP, and volume pullbacks | entry: Enter long when price pulls back to EMA 9/21 above VWAP and breaks above the high of a bullish confirmation candle (body >= 50%) | exit: Exit at minimum 1:2 risk-reward target | stop: 1 tick below the swing low of the pullback
- [new/yes] 5-minute intraday short strategy using EMA 9, EMA 21, VWAP, and volume pullbacks | entry: Enter short when price pulls back to EMA 9/21 below VWAP and breaks below the low of a bearish confirmation candle (body >= 50%) | exit: Exit at minimum 1:2 risk-reward target | stop: 1 tick above the swing high of the pullback
