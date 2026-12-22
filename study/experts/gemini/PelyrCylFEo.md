# Iron Condor Explained | Options Payoff Structure & Risk (Educational)
स्रोत: transcript: Ganesh Sharma · https://www.youtube.com/watch?v=PelyrCylFEo · Gemini ने पढ़ा 2026-12-22 03:37 UTC

## Point-by-point
- Iron Condor is a four-option structure combining a put spread below the current price and a call spread above the current price, all with the same expiry date.
- Short strangle involves naked selling of an ATM call and an ATM put, which carries unlimited risk. Iron Condor caps this risk by adding protective OTM option buys.
- Structure setup distance: The distance from ATM to short call and short put should be symmetrical, and the wing protection width (OTM buy distance) should also be kept equal on both sides for conceptual study.
- Net credit calculation: Selling options generates credit, while buying protective options requires debit. In an Iron Condor, total net credit is smaller than a short strangle due to the cost of protection.
- Maximum Profit Condition: Maximum profit is limited to the initial net credit received. It occurs when the underlying price expires exactly between the inner (short) strikes or at the ATM strike.
- Maximum Loss Calculation: Max loss occurs when the price expires beyond the outer (winged/bought) strikes. Formula for max loss per lot = (Wing Width - Net Credit) multiplied by lot size.
- Upper Break Even Calculation: Short Call Strike + Net Credit received.
- Lower Break Even Calculation: Short Put Strike - Net Credit received.
- Greek Profile - Theta: Positive in Iron Condor (due to net credit), acting as a friend by decaying time value daily if the market remains range-bound.
- Greek Profile - Vega: Negative in Iron Condor. It acts as a friend only if Implied Volatility (IV) drops, but acts as an enemy if IV rises.
- Greek Profile - Delta: Starts near zero when the Iron Condor is initially established symmetrically, shifting direction as the underlying moves.
- Greek Profile - Gamma: Negative, accelerating option premium losses rapidly if a sudden breakout occurs.
- Favorable Conditions: Performs better historically during low volatility contraction, limited price movement, and range-bound/sideways markets.
- Unfavorable Conditions: Performs poorly when strong directional trends or large unexpected price moves occur, causing volatility expansion and rapid losses.

## Niyam
- [known/yes] Sell an Iron Condor with equal distance between short strikes and symmetrical wing widths on the same expiry date | entry: Sell ATM+X Call, Buy ATM+Y Call, Sell ATM-X Put, Buy ATM-Y Put simultaneously | exit: Hold till expiry or book at desired profit/loss | stop: Defined by outer wing protection (Max Loss limit)
- [new/yes] Calculate Upper Break Even for an Iron Condor by adding net credit to the short call strike | entry: Short Call Strike + Net Credit | exit: Not applicable (calculation formula) | stop: Not applicable
- [new/yes] Calculate Lower Break Even for an Iron Condor by subtracting net credit from the short put strike | entry: Short Put Strike - Net Credit | exit: Not applicable (calculation formula) | stop: Not applicable
- [new/yes] Calculate Maximum Loss for an Iron Condor using the formula (Wing Width - Net Credit) * Lot Size | entry: (Wing Width - Net Credit) multiplied by lot quantity | exit: Not applicable (calculation formula) | stop: Not applicable
