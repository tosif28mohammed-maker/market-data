# Nifty Weekly Option Selling Strategy (Theta Decay)
स्रोत: transcript: IBBM Academy · https://www.youtube.com/watch?v=tXmTmViiJLI · Gemini ने पढ़ा 2026-12-30 04:32 UTC

## Point-by-point
- Setup uses 2-hour timeframe with 9-period Simple Moving Average (SMA 9).
- Entry Trigger: When a 2-hour candle closes below SMA 9, sell OTM Weekly Call Option. When a 2-hour candle closes above SMA 9, sell OTM Weekly Put Option.
- Option Selection: Sell OTM options with a premium range of Rs 80-100. If not available in the current week, move to the next week's expiry.
- Hedging: Buy an OTM option of the same expiry at a distance of 2% to 2.5% from the sold strike price.
- Exit/Rollover: If the 2-hour candle closes on the opposite side of the SMA 9, book the trade. If the trade continues, roll over the position to the next week one day before expiry to avoid gamma risk.
- Event Management: Avoid trading during known major events (e.g., Budget, policy announcements) to prevent unexpected volatility.
- Position Sizing: Based on a 10-lot standard, requiring approximately Rs 7 lakh margin per 10 lots (Rs 70k per lot) plus MTM buffer.

## Niyam
- [new/yes] Sell OTM Weekly Call/Put (Rs 80-100 premium) based on 2-hour SMA 9 crossover with 2-2.5% OTM hedge. | entry: 2-hour candle close above/below SMA 9 | exit: Opposite SMA 9 crossover or 1 day before expiry (rollover) | stop: No fixed SL; exit on SMA 9 crossover
