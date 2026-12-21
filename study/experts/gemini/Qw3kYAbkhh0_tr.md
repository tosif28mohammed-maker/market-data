# Iron Condor Strategy in Options Trading Complete Guide
स्रोत: transcript: Trade4wealth-Stock Market Training  · https://www.youtube.com/watch?v=Qw3kYAbkhh0 · Gemini ने पढ़ा 2026-12-21 21:48 UTC

## Point-by-point
- Iron Condor is a neutral, limited profit, and defined risk options strategy consisting of four legs with the same underlying, same expiry, and equal quantity: sell OTM put, buy lower strike put (downside protection), sell OTM call, and buy higher strike call (upside protection).
- Maximum loss formula for Iron Condor: Wider wing width minus total net credit (e.g., 300 points spread width minus 100 points credit equals 200 points maximum loss).
- Lower break-even point equals Short Put minus net credit received; Upper break-even point equals Short Call plus net credit received.
- High Probability of Profit (PoP) does not guarantee profitability if the average loss significantly outweighs the average win (e.g., 90% win rate with small wins and one large loss can result in negative expected value before costs).
- Evaluate trades using a structured sequence: select underlying and liquid expiry, check market context/events, determine implied volatility (IV) expected move, select short put/call strikes using delta/premium/risk, calculate protective wings and maximum loss, and check order book depth/bid-ask spread before executing the four-leg basket with a limit price.
- Standard short Iron Condor is generally short Vega (hurt by rising IV, helped by falling IV) and has positive Theta (time decay), while short options create negative Gamma which increases rapidly near the short strikes as expiry approaches.
- Entry timeframe evaluated by some traders is approximately 45 days to expiry, and exit framework tested around 15 days to expiry to balance time decay benefits against gamma risk.
- Exit Rule 1 (Profit Target): Close the entire four-leg position when the debit to buy back the Iron Condor reaches the target net debit (e.g., capturing 50 points gross profit from an initial 100 points credit).
- Exit Rule 2 (Time Exit): Exit around 15 days to expiry as planned in the tested strategy rather than holding till expiry for extra theta.
- Exit Rule 3 (Risk Exit): Pre-define maximum rupee loss per lot before entry based on risk budget, calculate position size using max loss per lot multiplied by current lot size, and do not rely on random multiplier rules or rolling losing positions without recalculating risk.

## Niyam
- [new/yes] Execute an Iron Condor by selling an OTM put, buying a lower strike put, selling an OTM call, and buying a higher strike call with identical quantity and expiry, ensuring maximum loss equals wing width minus net credit. | entry: Sell OTM Put, Buy Lower Strike Put, Sell OTM Call, Buy Higher Strike Call simultaneously as a 4-leg basket order with limit price | exit: Exit entire 4-leg position at pre-defined profit target debit or 15 days to expiry | stop: Pre-defined max rupee loss per lot based on account risk budget
