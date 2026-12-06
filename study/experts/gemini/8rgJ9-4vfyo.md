# ₹10K BTST Bank Nifty Option Buying Strategy – Part 2
स्रोत: transcript: Sanket Thakar, CMT [groq] · https://www.youtube.com/watch?v=8rgJ9-4vfyo · Gemini ने पढ़ा 2026-12-06 18:07 UTC

## Point-by-point
- Strategy type: BTST (Buy Today, Sell Tomorrow) Bank Nifty options.
- Time of day to start: 9:20 AM on the trading day (Monday in the example) – open the option chain at this time.
- Filter 1: Choose strike prices that are within roughly ₹100 of the Bank Nifty spot price (i.e., nearest‑ATM strikes). Do NOT use far OTM strikes.
- Filter 2: Look only at the nearest‑ATM call and put options; ignore deep OTM contracts.
- Entry trigger: When the price of the selected call **or** put option rises **50 %** above its price at 9:20 AM, buy that option.
- Both‑side rule: If both the call and the put each achieve a 50 % price rise on the same day, you may take positions in both.
- Stop‑loss rule: Place a stop‑loss **50 % below the entry price** of the option you bought.
- Exit rule – no profit target: Hold the position overnight and square‑off the next trading day at the market price (i.e., at the Bank Nifty level around 925 points).
- Intraday stop rule: If the 50 % stop‑loss is hit during the same day, exit immediately; otherwise keep the trade alive for the next‑day square‑off.
- No‑trade day rule: If no option moves up 50 % during the day, do nothing – stay flat for the whole day.
- Underlying market: Bank Nifty index options (weekly expiry assumed, not explicitly stated).
- Data needed for testing: Intraday option price series (tick or 5‑minute bars) and Bank Nifty spot price to compute the ₹100‑near‑ATM filter.
- Position sizing: Not mentioned in the video ("number not given").

## Niyam
- [known/yes] Open option chain at 9:20 AM and select call & put strikes within ±₹100 of Bank Nifty spot price. | entry: N/A (filter step) | exit: N/A | stop: N/A
- [known/yes] Enter a long position in the selected call **or** put when its price rises 50 % above the price observed at 9:20 AM. | entry: Buy when option price ≥ 1.5 × price_at_9:20 | exit: Square‑off next trading day at market price (or earlier if stop‑loss hits) | stop: Place stop‑loss at 50 % below entry price
- [known/yes] If both the call and the put each achieve a 50 % price rise on the same day, you may take positions in both. | entry: Buy both call and put when each meets the 50 % rise condition | exit: Square‑off next day at market price (or earlier if stop‑loss hits) | stop: Each position gets its own 50 % below‑entry stop‑loss
- [known/yes] Place a stop‑loss 50 % below the entry price of each option trade. | entry: N/A (applies after entry) | exit: Triggered when price falls to stop level | stop: Entry_price × 0.5
- [known/yes] Do not set any profit target; close the position the next trading day at the prevailing Bank Nifty level (≈ 925 points). | entry: N/A | exit: Square‑off at next day market price (or at stop‑loss if hit earlier) | stop: N/A (stop‑loss handled separately)
- [known/yes] If no option moves up 50 % during the trading day, stay flat and take no trade. | entry: N/A | exit: N/A | stop: N/A
