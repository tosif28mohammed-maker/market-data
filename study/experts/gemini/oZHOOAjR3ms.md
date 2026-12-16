# Inside a Tested Gold Trading Strategy (Logic, Rules, Results, Pseudocode)
स्रोत: transcript: Algo Trading Studio · https://www.youtube.com/watch?v=oZHOOAjR3ms · Gemini ने पढ़ा 2026-12-16 06:45 UTC

## Point-by-point
- Gold (X-AUSDCF) algorithmic breakout strategy developed with in-sample testing from 2008-2011 and out-of-sample testing up to the present.
- Long entry setup: When RSI reverses and turns upward, place a pending buy stop order above the previous week's high.
- Short entry setup: When RSI stops rising and turns downward, place a pending sell stop order below the previous week's low.
- Order validity / Time filter: Pending orders automatically cancel if not triggered within 4.5 hours or 9 candles.
- Stop-loss is dynamically calculated at 2.9 times the Average True Range (ATR).
- Profit target is dynamically calculated at 4.8 times the Average True Range (ATR).
- Weekend risk management: All open positions are mandatorily closed on Friday at 21:00 CET (15:00 New York time) to avoid weekend drawdowns.
- System maintains zero directional bias, holds only one position at a time without overlapping long and short components, and does not use trailing stops or break-even moves.

## Niyam
- [new/yes] Gold breakout strategy using RSI reversal direction and previous week's high/low breach with ATR-based SL and target | entry: For Long: RSI turns upward, place buy stop above previous week's high. For Short: RSI turns downward, place sell stop below previous week's low. | exit: Exit on ATR-based profit target or stop-loss, or mandatory exit on Friday at 21:00 CET. | stop: 2.9 * ATR
