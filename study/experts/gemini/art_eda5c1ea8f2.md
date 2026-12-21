# From a ₹48,000 Backtest Loss to ₹1 Lakh Profit – Rethinking Short Straddles | Day 2
स्रोत: transcript: TradingQnA (article) · https://tradingqna.com/t/from-a-48-000-backtest-loss-to-1-lakh-profit-rethinking-short-straddles-day-2/200259 · Gemini ने पढ़ा 2026-12-21 18:03 UTC

## Point-by-point
- Initial testing of 9:20 AM ATM Short Straddle without stop-loss or hedging showed that single trending days wipe out multiple days of profit.
- Adding a 25% stop-loss on each leg of the straddle resulted in a ₹48,000 loss because intraday fluctuations triggered both legs frequently (23 days).
- Increasing the stop-loss to 45% and implementing a cost-to-cost stop-loss on the surviving leg reduced the frequency of double stop-loss days from 23 to 7.
- The strategy improved significantly by moving away from daily selling and instead using a directional filter based on a 9:30 AM liquidity-trap detection.

## Niyam
- [new/yes] Nifty 9:20 AM ATM Short Straddle with 45% stop-loss on each leg and cost-to-cost trailing on the surviving leg | entry: Sell ATM Call and Put at 9:20 AM | exit: Market close | stop: 45% stop-loss on each leg; move surviving leg to cost-to-cost
