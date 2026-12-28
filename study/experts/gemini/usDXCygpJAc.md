# 5-15-50 EMA + Credit Spread Strategy
स्रोत: transcript: Dhan ⚡ · https://www.youtube.com/watch?v=usDXCygpJAc · Gemini ने पढ़ा 2026-12-28 03:48 UTC

## Point-by-point
- Use 3 moving averages (5, 15, and 50 EMA) on a 90-minute time frame.
- Completely Bearish market condition: When 5 EMA is below 15 EMA and 15 EMA is below 50 EMA.
- Completely Bullish market condition: When 5 EMA is above 15 EMA and 15 EMA is above 50 EMA.
- Sideways market condition: When moving averages overlap or are entangled without a clear single-file alignment.
- Bear Call Spread execution: Sell 30 Delta Call and buy 12 Delta Call of monthly expiry when moving averages show bearish alignment.
- Bull Put Spread execution: Sell 30 Delta Put and buy 12 Delta Put of monthly expiry when moving averages show bullish alignment.
- Iron Condor execution: Combine Bear Call Spread and Bull Put Spread based on moving average inclination when the market is sideways.
- Profit Booking rule: Exit the credit spread position when 70% of the maximum possible profit is achieved.
- Adjustment rule: Add or remove opposite-side spreads (e.g., adding a lower delta put/call spread) dynamically when moving averages cross over or partially entangle, transforming the structure into an Iron Condor or directional spread as dictated by the 5, 15, 50 EMA sequence.

## Niyam
- [new/yes] Execute a Bear Call Spread (Sell 30 Delta Call, Buy 12 Delta Call of monthly expiry) on Nifty when 5 EMA is below 15 EMA and 15 EMA is below 50 EMA on the 90-minute timeframe. | entry: Sell 30 Delta Call and Buy 12 Delta Call | exit: Book profit at 70% of maximum profit or when moving averages change alignment | stop: Managed via credit spread defined risk and dynamic hedge adjustments
- [new/yes] Execute a Bull Put Spread (Sell 30 Delta Put, Buy 12 Delta Put of monthly expiry) on Nifty when 5 EMA is above 15 EMA and 15 EMA is above 50 EMA on the 90-minute timeframe. | entry: Sell 30 Delta Put and Buy 12 Delta Put | exit: Book profit at 70% of maximum profit or when moving averages change alignment | stop: Managed via credit spread defined risk and dynamic hedge adjustments
- [new/yes] Construct an Iron Condor by combining Bear Call and Bull Put spreads when 5, 15, and 50 EMAs are entangled/sideways on the 90-minute timeframe, adjusting delta weights based on directional inclination. | entry: Combine Bear Call Spread (30/12 delta) and Bull Put Spread (lower delta hedge) when moving averages entangle | exit: Exit/adjust when EMAs realign into a directional trend or 70% max profit reached | stop: Defined risk via option spreads
