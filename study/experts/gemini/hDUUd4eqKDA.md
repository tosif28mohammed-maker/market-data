# Intraday Options Weekly Strangle Selling Strategy with Delta Adjustment
स्रोत: transcript: Edge Over Tips · https://www.youtube.com/watch?v=hDUUd4eqKDA · Gemini ने पढ़ा 2026-12-26 03:59 UTC

## Point-by-point
- Strategy is executed intraday by selling weekly expiry out-of-the-money (OTM) Call and Put options (Strangle) based on monthly option chain calculations.
- Do not execute this strategy on 0 DTE or 1 DTE days due to high theta decay risk against blue-line bracket swings.
- Trading window starts daily after 9:45 AM (or around 10:15 AM when volatility settles) and positions must be squared off by 3:00 PM to 3:15 PM.
- Calculation of strikes: Find monthly ATM strike, add the monthly ATM Call premium plus extra buffer/distance to determine weekly Call strike. Similarly, subtract monthly ATM Put premium and distance to determine weekly Put strike.
- Roll/Adjustment rule: Add the premiums of both sold legs and divide by 2 to get the target premium difference. When the strike price difference between legs matches this value, exit the profitable leg and shift it to match the delta of the losing leg.
- Daily cycle reset: Do not carry positions overnight; close at 3:00-3:15 PM and repeat fresh monthly chain calculations the next morning.
- Expiry transition rule: Use the current month's expiry calculations until the 18th of the month. Starting from the 19th, shift calculations to the next month's expiry while still trading weekly contracts.

## Niyam
- [new/yes] Sell weekly OTM Call and Put options intraday derived from monthly option chain calculations, avoiding 0 and 1 DTE days. | entry: Sell weekly OTM Call and Put options calculated via monthly ATM strike +/- ATM premiums at 10:15 AM. | exit: Square off all positions by 3:00 PM - 3:15 PM daily. | stop: Managed via delta adjustment or maximum loss limit of 1% to 2% of capital.
- [new/yes] Execute option leg adjustment when the strike price difference between the two legs equals the average of both sold option premiums (Premium 1 + Premium 2 / 2). | entry: Exit the profitable leg and shift it to match the current delta of the losing leg. | exit: Square off at 3:00 PM or when target/stop is reached. | stop: 1% to 2% of capital max loss.
- [new/yes] Transition monthly calculation base for weekly option strikes on the 19th of the current month. | entry: Calculate strikes using next month's option chain starting from the 19th of the current month while executing weekly contracts. | exit: 3:00 PM intraday square off | stop: Not applicable
