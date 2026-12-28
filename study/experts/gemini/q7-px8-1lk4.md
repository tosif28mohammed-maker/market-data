# LOW RISK INTRADAY SETUP FOR NIFTY & SENSEX | OPTION SELLING STRATEGY
स्रोत: transcript: StockShodh · https://www.youtube.com/watch?v=q7-px8-1lk4 · Gemini ने पढ़ा 2026-12-28 03:48 UTC

## Point-by-point
- Strategy is executed at 9:40 AM for Nifty and Sensex weekly options (1DTE / 0DTE) based on Open Interest (OI) sum and VWAP candle close.
- Trading Days: Monday & Tuesday trade Nifty, Wednesday & Thursday trade Sensex, Friday no trade.
- Data collection period: 9:15 AM to 9:40 AM (25 minutes for VWAP and OI to build).
- OI calculation method: Sum of ATM and two OTM strikes for Calls, and sum of ATM and two OTM strikes for Puts using Change in OI or accumulated OI (video mentions total/change in OI sum).
- VWAP filter: Check 5-minute candle closing at 9:40 AM (TradingView 9:45 candle representing 9:40 close). Close above VWAP = Bullish, Close below VWAP = Bearish.
- Directional Setup - Bearish (Sell Call): When OI is Bearish (Call OI > Put OI) AND VWAP candle close is Below VWAP. Sell ATM Call, buy hedge 700 points away for Nifty (2000 points away for Sensex), and set 70% stop-loss on short leg.
- Directional Setup - Bullish (Sell Put): When OI is Bullish (Put OI > Call OI) AND VWAP candle close is Above VWAP. Sell ATM Put, buy hedge 700 points away for Nifty (2000 points away for Sensex), and set 70% stop-loss on short leg.
- Non-Directional Setup - Straddle: When OI and VWAP show contradictory signals (e.g., OI is Bearish but VWAP is Bullish, or vice versa), create an ATM Straddle (Sell ATM Call & ATM Put), buy hedges on both sides (700 pts for Nifty, 2000 pts for Sensex), and set 50% stop-loss on each individual short leg.
- Execution and Exit: Execute at exactly 9:40 AM, do no mid-day adjustments, and square off/book profits at 3:20 PM to 3:25 PM (15:20 / 15:25).

## Niyam
- [new/yes] Trade Nifty weekly options on Monday and Tuesday, and Sensex weekly options on Wednesday and Thursday (1DTE or 0DTE), avoiding Friday completely. | entry: 9:40 AM | exit: 3:25 PM | stop: none
- [new/yes] At 9:40 AM, calculate total OI by summing ATM and two OTM strikes for both Calls and Puts; if Call OI > Put OI, bias is bearish, else bullish. | entry: 9:40 AM | exit: 3:25 PM | stop: none
- [new/yes] At 9:40 AM, check 5-minute index chart VWAP: if candle closes above VWAP, bias is bullish; if below, bias is bearish. | entry: 9:40 AM | exit: 3:25 PM | stop: none
- [new/yes] When OI is Bearish and VWAP close is Below VWAP, sell ATM Call option, buy Nifty 700-points (Sensex 2000-points) OTM Call hedge, and place 70% stop-loss on short leg. | entry: 9:40 AM | exit: 3:25 PM | stop: 70% of premium received
- [new/yes] When OI is Bullish and VWAP close is Above VWAP, sell ATM Put option, buy Nifty 700-points (Sensex 2000-points) OTM Put hedge, and place 70% stop-loss on short leg. | entry: 9:40 AM | exit: 3:25 PM | stop: 70% of premium received
- [new/yes] When OI and VWAP signals contradict each other, sell ATM Straddle (Sell ATM Call and ATM Put), buy Nifty 700-points (Sensex 2000-points) hedges on both sides, and place 50% stop-loss on each individual short leg. | entry: 9:40 AM | exit: 3:25 PM | stop: 50% of premium received per leg
