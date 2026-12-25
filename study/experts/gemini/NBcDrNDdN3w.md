# Combined Put Ratio and Call Ratio Spread Strategy (Iron Condor variant)
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=NBcDrNDdN3w · Gemini ने पढ़ा 2026-12-25 02:51 UTC

## Point-by-point
- Monthly expiry option trade setup combining a Put Ratio Spread and a Call Ratio Spread simultaneously on the same expiry date to create a wide neutral range trade.
- Initial trade setup example taken when Nifty is around 22,929:
- Put Ratio Spread: Buy 1 lot of 22,000 Put and Sell 2 lots of 21,500 Put.
- Call Ratio Spread: Buy 1 lot of 24,200 Call (adjusted from 24,100 for better credit) and Sell 2 lots of 24,500 Call.
- Net credit received: Approximately Rs 9,500 with total margin deployed around Rs 2.36 Lakhs.
- Break-even range achieved: Lower break-even around 20,853 and upper break-even around 24,947 (approx 4000 points total safety range).
- Adjustment rule: Do not adjust immediately at break-even points; wait for specific directional breaches (e.g., if Nifty breaks the short put strike of 21,500 or short call strike of 24,500).
- Profit booking rule: Aim for 3% to 4% net return (or 80% of maximum potential profit, e.g., capturing Rs 8,400 out of Rs 9,500 max profit) rather than waiting till the exact expiry date.
- Vega and Theta benefit: High India VIX aids option decay (Theta and Vega drop) benefiting the net credit received even if the market stays range-bound.

## Niyam
- [new/yes] Create a combined monthly option spread by deploying a Put Ratio Spread and a Call Ratio Spread simultaneously when Nifty has high volatility. | entry: Buy 1 OTm Put, Sell 2 OTM Puts lower; Buy 1 OTM Call, Sell 2 OTM Calls higher to secure a net credit of approx Rs 9,500 with ~Rs 2.3-2.4L margin | exit: Exit when 3% to 4% net return or 80% of max potential profit is achieved, or square off when legs become worthless | stop: No strict stop-loss in points, managed via adjustments when short strikes are breached
