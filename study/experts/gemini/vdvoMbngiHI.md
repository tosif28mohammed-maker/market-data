# IRON CONDOR OPTIONS STRATEGY | Strike Selection, Adjustments & Entry Timing
स्रोत: transcript: The Honest Chart · https://www.youtube.com/watch?v=vdvoMbngiHI · Gemini ने पढ़ा 2026-12-18 01:51 UTC

## Point-by-point
- Iron Condor is a 4-leg options selling strategy combining a lower bull put credit spread and an upper bear call credit spread.
- Strike selection example given index at 25,000 with 50-point strike intervals: Sell call 2 strikes above (25,100), buy call 5 strikes above (25,250); sell put 1 strike below (24,950), buy put 4 strikes below (24,800).
- Net credit calculation example: Lower put spread gives 50 points credit (buy put at 30, sell put at 80), upper call spread gives 45 points credit (sell call at 70, buy call at 25), total net credit is 95 points.
- Maximum loss per unit equals spread width minus net credit (150 - 95 = 55 points).
- Lower break-even point is Short Put Strike minus Net Credit (24,950 - 95 = 24,855); upper break-even point is Short Call Strike plus Net Credit (25,100 + 95 = 25,195).
- Position asymmetry: Provides 195 points upside room and 145 points downside room due to higher implied volatility in puts compared to calls.
- Entry timing filter: Do not enter as soon as the market opens; let the first 15 to 30 minutes settle to identify a stable range and good liquidity.
- Adjustment rules when the market moves against the position: Close the threatened spread and re-evaluate, or roll it to a higher/lower strike by closing existing legs and opening a new spread at a new strike after recalculating net credit and break-evens.
- Profit booking rule: Many traders book 50% to 70% of maximum profit rather than waiting for expiry to avoid increasing risk for diminishing returns.
- Position sizing rule: Risk 1% of total capital per trade to determine the number of lots based on per-unit maximum loss.

## Niyam
- [new/yes] Execute an Iron Condor by selling a call 2 strikes above ATM, buying a call 5 strikes above ATM, selling a put 1 strike below ATM, and buying a put 4 strikes below ATM using the same expiry and quantity. | entry: Sell call at ATM+2 strikes, Buy call at ATM+5 strikes, Sell put at ATM-1 strike, Buy put at ATM-4 strikes | exit: Book 50% to 70% of maximum profit or exit upon reaching risk limit / range breakout | stop: Max loss defined per unit by spread width minus net credit
- [new/yes] Avoid entering an Iron Condor during the first 15 to 30 minutes of market open; wait for the market to settle and establish a stable range and liquidity. | entry: Enter only after 15-30 minutes post market open | exit: Not applicable | stop: Not applicable
- [new/yes] Book profits on options credit spreads when 50% to 70% of the maximum potential credit/profit is achieved rather than holding until expiry. | entry: Iron Condor entry | exit: Book profit at 50% to 70% of max credit | stop: Max loss per unit
- [new/yes] Calculate position sizing for options selling by restricting total risk to 1% of account capital based on the per-unit maximum loss. | entry: Determine lot size using 1% capital risk divided by per-unit max loss multiplied by lot size | exit: Trade exit rules | stop: Per-unit max loss
- [new/yes] Adjust a threatened Iron Condor leg by closing the existing spread and rolling it to a higher or lower strike after recalculating net credit, maximum loss, and new break-even points. | entry: Roll position when short strike is threatened | exit: Close existing legs | stop: Recalculated max loss
