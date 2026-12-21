# Simple Options Trading Strategy Using VWAP & Bollinger Bands
स्रोत: transcript: Trader CA Mohit · https://www.youtube.com/watch?v=Q4ZsfXIDL0M · Gemini ने पढ़ा 2026-12-21 01:41 UTC

## Point-by-point
- Use 5-minute timeframe for index options trading (Nifty, BankNifty, Sensex, Midcap).
- Indicator 1: Bollinger Bands with default settings (Period 20, Multiplier 2).
- Indicator 2: VWAP (Volume Weighted Average Price).
- Short/Put Entry Setup: Price touches and closes above the Upper Bollinger Band; VWAP must be higher than the Middle Bollinger Band; a red candle closes below the VWAP.
- Short/Put Execution: Enter a Put option trade at the low of the signal red candle; place the stop loss at the high of that red candle.
- Long/Call Entry Setup: Price touches and closes below the Lower Bollinger Band; VWAP must be lower than the Middle Bollinger Band; a green candle closes above the VWAP.
- Long/Call Execution: Enter a Call option trade at the high of the signal green candle; place the stop loss at the low of that green candle.
- Target & Risk-Reward: Maintain a risk-reward ratio of 1:2.5 (or up to 1:3 - 1:4 if holding longer or via BTST).
- Candle Size Management: If the signal candle is very large, place the stop loss at its 50% midpoint and calculate the 1:2.5 target based on that reduced stop-loss distance.
- BTST Rule: If an entry signal occurs around 3:00 PM to 3:05 PM, carry the position forward as BTST to capture momentum the next morning.
- Re-entry Rule: If the stop loss is hit immediately and the price remains within the same range without major movement, a maximum of 1 re-entry is allowed. Never take more than 2 entries per setup day.

## Niyam
- [new/yes] Short index options when price closes above Upper Bollinger Band, VWAP is above Middle Bollinger Band, and a red candle closes below VWAP | entry: At the low of the signal red candle crossing below VWAP | exit: 1:2.5 risk-reward target | stop: High of the signal red candle (or 50% midpoint if the candle is too large)
- [new/yes] Long index options when price closes below Lower Bollinger Band, VWAP is below Middle Bollinger Band, and a green candle closes above VWAP | entry: At the high of the signal green candle crossing above VWAP | exit: 1:2.5 risk-reward target | stop: Low of the signal green candle (or 50% midpoint if the candle is too large)
