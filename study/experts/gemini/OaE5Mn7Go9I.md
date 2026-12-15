# Daily Income Options Selling Strategy | Simple Intraday Options Selling Strategy
स्रोत: transcript: Nifty Learning with Brijesh · https://www.youtube.com/watch?v=OaE5Mn7Go9I · Gemini ने पढ़ा 2026-12-15 16:19 UTC

## Point-by-point
- Strategy uses a 15-minute timeframe for intraday options selling.
- Indicator: RSI (14 period) with a fixed level at 50.
- Logic: If RSI is above 50, sell Put options (Bullish). If RSI is below 50, sell Call options (Bearish).
- Entry: Triggered when RSI crosses above or below 50 on a 15-minute candle close.
- Exit: Exit at 3:15 PM or if the RSI crosses back to the opposite side of 50 (loss booking).
- Strike Selection: Use At-the-Money (ATM) or slightly Out-of-the-Money (OTM) strikes (100-200 points OTM).
- Hedging: Always buy an OTM option (100 points away) to define the maximum loss.
- Execution: No overnight positions; all trades must be closed within the same day.
- Screen Time: Requires active monitoring of the screen or an automated scanner to alert when the RSI 50 level is breached.

## Niyam
- [new/yes] Sell Call options when 15-min RSI (14) closes below 50; Sell Put options when it closes above 50. | entry: 15-min candle close above/below RSI 50 | exit: 3:15 PM or when RSI crosses back to the opposite side of 50 | stop: Defined by the hedged OTM option
