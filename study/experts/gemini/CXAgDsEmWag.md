# Moving Average Based Option Strategy
स्रोत: Dhan (YouTube) · https://www.youtube.com/watch?v=CXAgDsEmWag · Gemini ने पढ़ा 2026-12-13 00:22 UTC

## Point-by-point
- The strategy uses three Exponential Moving Averages (EMA): 5, 15, and 50.
- The strategy is based on the relative positioning of these EMAs to determine market trend.
- Bearish signal: 5 EMA < 15 EMA < 50 EMA. Execute Bear Call Spread.
- Bullish signal: 5 EMA > 15 EMA > 50 EMA. Execute Bull Put Spread.
- Sideways/Consolidation: Use Iron Condor.
- Bear Call Spread execution: Sell 30 Delta Call, Buy 12 Delta Call.
- Profit taking: Close the position when 70% of the maximum possible profit is achieved.

## Niyam
- [new/yes] Execute Bear Call Spread when 5 EMA < 15 EMA < 50 EMA | entry: Sell 30 Delta Call, Buy 12 Delta Call when 5 EMA < 15 EMA < 50 EMA | exit: Close position at 70% of max profit | stop: Not specified
- [new/yes] Execute Bull Put Spread when 5 EMA > 15 EMA > 50 EMA | entry: Sell 30 Delta Put, Buy 12 Delta Put when 5 EMA > 15 EMA > 50 EMA | exit: Close position at 70% of max profit | stop: Not specified
