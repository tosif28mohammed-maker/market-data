# Futures Trading – Complete Guide and Hedging Setup
स्रोत: transcript: Satish Kumar · https://www.youtube.com/watch?v=IWH4d3YoZJg · Gemini ने पढ़ा 2026-12-26 02:41 UTC

## Point-by-point
- Future contracts have a 3-month open contract window (current month, next month, and far month).
- Traders should trade only in the current month's contract to ensure high liquidity for immediate order execution.
- Future prices usually trade at a 50 to 100 point premium compared to the spot price due to interest cost of leverage, and both converge on expiry day.
- Margin requirement for index futures (like Nifty) is roughly 10% to 15% of the total contract value, providing about 80% to 90% leverage (approx Rs 2 lakh per lot).
- Positions can be carried forward to the next month's contract before expiry by executing a rollover (exiting current month and buying next month).
- Unlike options, futures contracts do not suffer from time decay (theta decay), meaning holding positions sideways does not erode premium value over time.
- Hedging a future position by simultaneously buying an Out-of-the-Money (OTM) put option drastically reduces the required margin capital (e.g., from ~Rs 1.88 lakh down to ~Rs 42,000) and caps maximum downside risk.

## Niyam
- [new/yes] Trade only in the current month expiry futures contract to ensure maximum liquidity and smooth execution. | entry: Execute buy or sell in current month contract | exit: Rollover to next month or exit before expiry | stop: As per technical analysis or hedge structure
- [new/yes] Hedge a long index futures position by buying a corresponding OTM put option in a basket order to reduce margin requirements and cap downside risk. | entry: Buy index future and simultaneously buy OTM put option in a single basket | exit: Exit both legs together on target or stop-loss | stop: Limited by the hedged option structure
