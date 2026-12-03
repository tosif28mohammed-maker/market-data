# Hit & Forget Options Trading Strategy
स्रोत: transcript: Equity Income · https://www.youtube.com/watch?v=-79bvB---FQ · Gemini ने पढ़ा 2026-12-03 10:27 UTC

## Point-by-point
- Strategy Type: 4-Leg Cross-Expiry (Weekly + Monthly) Calendar Diagonal Spread on Nifty.
- Leg 1: Buy Monthly Expiry ATM Put option (1 lot).
- Leg 2: Sell Weekly Expiry ITM Put option (~200 points in-the-money) (1 lot).
- Leg 3: Buy Weekly Expiry Call option (ATM/liquid strike) (1 lot).
- Leg 4: Sell Monthly Expiry ITM Call option (1 strike in-the-money) (1 lot).
- Payoff Profile: Defined risk strategy with very low maximum loss (~₹568 - ₹573 per lot, ~22 Nifty points) and high reward (>₹4,000 per lot). Downside or upside gap risk is minimal due to full hedging.
- Risk Mitigation / Adjustment Rule: Max loss (~22 points) can be reduced by 50%+ (down to ~₹243) by selling an additional far OTM call option in the monthly contract or creating a 3:1 credit spread.
- Greek Sensitivity Warning: Cross-expiry strategies involve two different expiry cycles; payoff graphs in simulators can diverge from reality due to implied volatility skew and Vega differences across weekly vs monthly tenors.

## Niyam
- [new/yes] Nifty me 4-leg Weekly-Monthly diagonal spread banayein: Monthly ATM Put Buy (1 lot), Weekly ~200 pts ITM Put Sell (1 lot), Weekly ATM Call Buy (1 lot), aur Monthly 1-strike ITM Call Sell (1 lot) | entry: Current month ke shuru/chaotic market me: 1 lot Monthly ATM Put buy karein, 1 lot Weekly 200-pt ITM Put sell karein, 1 lot Weekly ATM Call buy karein, aur 1 lot Monthly 1-strike ITM Call sell karein | exit: Weekly expiry par target (~₹3000-₹4000 profit) aane par ya expiry close par square off karein | stop: Fixed max theoretical loss capped around ₹568-₹573 (~22 points)
- [new/yes] 4-Leg Cross-Expiry position me max risk (~22 points/₹568) ko aadha (<₹243) karne ke liye monthly cycle me far OTM Call sell karke 3:1 credit ratio add karein | entry: Jab base 4-leg strategy active ho aur max risk ko aur reduce karna ho, tab Monthly option chain me deep OTM Call sell karke additional premium collect karein | exit: Base strategy ke sath exit karein | stop: Defined by overall spread boundaries
- [new/no] Dual-expiry (weekly vs monthly) option strategies me theoretical simulator payoff par 100% bharosa na karein kyunki weekly aur monthly tenors me Vega aur Theta decay speed ka antar real P&L ko alter karta hai | entry: Strategy planning phase | exit: N/A | stop: N/A
