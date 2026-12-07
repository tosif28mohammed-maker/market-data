# Nifty Option Selling Strategy | Dual Expiry Setup with Time Based Adjustments
स्रोत: transcript: Option Seekho Academy [groq] · https://www.youtube.com/watch?v=4UhOlBNtCkw · Gemini ने पढ़ा 2026-12-07 03:53 UTC

## Point-by-point
- 1. Dual‑expiry Nifty option selling with 200‑point OTM puts and 500/900‑point OTM calls.
2. Adjustments at break‑even and second‑last weekly expiry.
3. Fully hedged; no loss if adjustments done before expiry.
4. No technical analysis required; strategy relies on option strikes and expiry dates.
5. Maximum two adjustments per month to keep risk manageable.

## Niyam
- [new/yes] Sell 2 lots of Nifty put options 200 points OTM at first month expiry | entry: sell 2 lots put 200 OTM | exit:  | stop: 
- [new/yes] Buy 2 lots of Nifty put options 200 points OTM at next month expiry | entry: buy 2 lots put 200 OTM | exit:  | stop: 
- [new/yes] Buy 1 lot of Nifty call options 500 points OTM at first month expiry | entry: buy 1 lot call 500 OTM | exit:  | stop: 
- [new/yes] Sell 1 lot of Nifty call options 900 points OTM at first month expiry | entry: sell 1 lot call 900 OTM | exit:  | stop: 
- [new/yes] Buy 1 lot of Nifty put options 600 points OTM when market approaches break‑even of original 200 OTM put | entry: buy 1 lot put 600 OTM | exit:  | stop: 
- [new/yes] Exit 1 lot of original 200 OTM put at second last weekly expiry | entry:  | exit: exit 1 lot of 200 OTM put | stop: 
- [new/yes] If market reverses after adjustment, exit the bought put and return to original position | entry:  | exit: exit bought put | stop: 
