# Monday Entry, Tuesday Exit: A Zero-Adjustment Nifty Option Selling Setup
स्रोत: transcript: Strategy in minutes [groq] · https://www.youtube.com/watch?v=9xW8VO1GQUo · Gemini ने पढ़ा 2026-12-08 06:11 UTC

## Point-by-point
- Speaker proposes a pure rule‑based Nifty weekly‑option selling system called “Matrix Calendar”.
- Entry is always taken on Monday at 3:16 PM (local time) and the position is closed on Tuesday for a target of +1 % or a stop‑loss of ‑1 %.
- Only Nifty index options are used; Sensex is avoided because weekly liquidity is poor.
- The strategy sells two lots (one call, one put) of the nearest weekly expiry with a delta of approximately 0.23. The strikes are chosen about 500 points OTM from the spot (or the nearest strike where delta≈0.23, preferably the 100‑point OTM strike for liquidity).
- A partial hedge is created by buying one lot each of the same call and put strikes 500 points further OTM on the same weekly expiry (so net exposure is one lot).
- A second hedge is added by buying one lot of the same strike in the next monthly expiry to make the overall vega positive and reduce IV risk.
- The system is back‑tested over the last three‑four months (≈12 weeks) with only one losing week; the rest were profitable.
- The trader stresses no chart analysis, no discretionary adjustments – just copy‑paste the rule set and back‑test before live trading.
- The rule works in both rising and falling IV environments, but the speaker prefers when India VIX is between 15 and 25 for best performance.

## Niyam
- [new/yes] Enter Nifty weekly‑option short strangle on Monday at 15:16 PM, selling 2 lots (1 call + 1 put) with delta≈0.23, strikes ≈500 points OTM from spot | entry: Sell 2 weekly lots (call & put) at delta 0.23, strike ~500 pts OTM | exit: Close entire position on Tuesday at +1 % profit | stop: Close entire position on Tuesday at -1 % loss
- [new/yes] After selling the weekly strangle, buy 1 lot each of the same call and put strikes 500 points further OTM on the same weekly expiry to partially hedge | entry: Buy 2 weekly lots (call & put) at strikes 500 pts farther OTM than sold strikes | exit: Close these hedge lots together with the main position on Tuesday | stop: N/A (hedge closed with main position)
- [new/yes] Buy 1 lot of the same strike in the next monthly expiry to make overall vega positive and neutralise IV risk | entry: Buy 1 monthly lot (call or put) at the exact strike sold weekly | exit: Close with main position on Tuesday | stop: N/A (closed with main position)
- [known/no] Do not trade Sensex weekly options; use Nifty only because weekly liquidity is insufficient for small accounts | entry: N/A | exit: N/A | stop: N/A
- [known/partly] Prefer to run the strategy when India VIX is between 15 and 25; the setup is claimed to work in both rising and falling VIX but performs best in this band | entry: N/A | exit: N/A | stop: N/A
