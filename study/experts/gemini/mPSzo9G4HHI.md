# Wheel Strategy with Futures
स्रोत: transcript: IBBM Academy · https://www.youtube.com/watch?v=mPSzo9G4HHI · Gemini ने पढ़ा 2026-12-26 16:15 UTC

## Point-by-point
- Execute the strategy on the morning after monthly expiry at 10:00 AM in liquid products.
- Sell a monthly expiry Put option with a delta of 25 or less, keeping the strike price close to spot (product range around 100-110 points maximum distance).
- Hedge the short put position by buying a weekly expiry OTM put option, allocating roughly 5% of the received monthly premium per week towards donation/hedging cost.
- Roll over or buy the weekly hedge option one day before weekly expiry at 1:15 PM.
- If the sold monthly put goes in-the-money (ITM) by at least 50 points on the weekly hedge rollover day, cover/exit both the sold put and the hedge option.
- Upon covering the ITM put, initiate a long futures position at the market price, and treat the sold put's strike price as the logical buy price for the futures contract.
- Immediately hedge the newly bought futures position by buying weekly expiry OTM put options 300 to 500 points away from the spot/futures price.
- Convert the position into a covered call structure by selling monthly call options at the exact same strike price as the original sold put (which equals the futures logical buy price).
- Eat theta from both calls and puts; hold the futures and short call until monthly expiry, then square off everything together on expiry day.

## Niyam
- [new/yes] Sell a monthly expiry put option with a delta of 25 or less, roughly 100-110 points max distance from spot, on the morning after monthly expiry at 10:00 AM. | entry: Sell OTM Put (Delta <= 25) | exit: Monthly expiry | stop: Hedged weekly via 5% premium allocation
- [new/yes] Hedge short monthly put by buying weekly expiry OTM put options using roughly 5% of the received monthly premium per week, and roll over/buy the hedge 1 day before expiry at 1:15 PM. | entry: Buy weekly OTM put | exit: 1 day before weekly expiry at 1:15 PM | stop: N/A
- [new/yes] On the weekly hedge rollover day, if the sold monthly put is ITM by 50 points or more, square off both the short put and weekly hedge, buy a futures contract, and sell monthly call options at the same strike price. | entry: Buy Futures and Sell Monthly Call at same strike | exit: Monthly expiry day | stop: Hedged via weekly OTM puts 300-500 points away
