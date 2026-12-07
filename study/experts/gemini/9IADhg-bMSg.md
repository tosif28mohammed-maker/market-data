# Overnight Nifty Weekly Options Buying Strategy (9:20 AM Trigger)
स्रोत: transcript: Trading Edge by PhonePe Invest [groq] · https://www.youtube.com/watch?v=9IADhg-bMSg · Gemini ने पढ़ा 2026-12-07 22:48 UTC

## Point-by-point
- Video describes a quant‑based, rule‑driven method for buying Nifty weekly options and carrying the position overnight.
- The method is built on the observation that ~39,000 points of the 20,000‑point Nifty move (≈195% of total move) came from overnight gaps, while intraday contributed a net –1,900 points.
- Therefore the strategy only takes trades that are expected to profit from the overnight move, not intraday swings.
- All trades are on Nifty weekly expiry contracts only.
- At 09:20 AM the trader scans the option chain for the nearest‑to‑ATM call and put whose strike lies within a 50‑75‑point band around the ATM (≈62.5 points from the current index level).
- Those two strikes are only marked – no order is placed yet.
- If, after 09:20, the price of either the marked call or the marked put rises by ≥50 % from its 09:20 price, a long position is entered in that option (the one that hit the 50 % rise).
- A stop‑loss is placed at 50 % below the entry price of the option.
- Profit is taken as soon as the option gains 70‑75 points (option‑price points) from the entry level.
- If the 70‑75‑point target is not reached by the next trading day’s opening (≈09:25 AM), the position is closed at market price.
- If both the call and the put hit their stop‑losses on the same day, no further trades are taken that day; trading resumes the next day.
- The rule set requires only the weekly Nifty option chain, real‑time option price, and a simple %‑change calculator – no fundamental data is used.

## Niyam
- [new/yes] Use only Nifty weekly expiry options | entry:  | exit:  | stop: 
- [new/yes] At 09:20 AM scan for the nearest‑to‑ATM call and put whose strike is within 50‑75 points of the ATM level | entry:  | exit:  | stop: 
- [new/yes] Mark the identified call and put but do not trade until price moves | entry:  | exit:  | stop: 
- [new/yes] Enter long when the marked call OR put price increases by ≥50 % from its 09:20 price | entry: price >= 1.5 × 09:20 price | exit:  | stop: 
- [new/yes] Set stop‑loss at 50 % below the entry price of the option | entry:  | exit:  | stop: price <= 0.5 × entry price
- [new/yes] Take profit when option price gains 70‑75 points from entry | entry:  | exit: price >= entry price + 70 points OR entry price + 75 points | stop: 
- [new/yes] If target not reached by next day 09:25 AM, close position at market | entry:  | exit: close at 09:25 AM next day if not exited earlier | stop: 
- [new/yes] If both call and put stop‑losses are hit on the same day, skip any further trades that day | entry:  | exit:  | stop: 
- [new/yes] Do not trade options whose strike lies outside the 50‑75‑point band from ATM | entry:  | exit:  | stop: 
- [new/no] Overnight gaps generate the majority of Nifty index moves; therefore focus on overnight‑oriented strategies | entry:  | exit:  | stop: 
