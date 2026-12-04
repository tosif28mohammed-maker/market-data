# Long‑term Nifty Short‑Strangle Options Strategy (Dec 2025)
स्रोत: transcript: Tosif laptop [groq] · https://www.youtube.com/watch?v=6Dd8zCD5rCg · Gemini ने पढ़ा 2026-12-04 21:35 UTC

## Point-by-point
- The video describes a long‑term short‑strangle on Nifty index options (Dec 2025 expiry).
- Sell one OTM put at ~21,000 and one OTM call at ~28,000 (≈6,000‑point width).
- Collect total premium ≈₹1.79 L (≈₹46,000 per lot) giving ~26 % return if neither strike is touched for the year.
- Use 2 lots per side (2 × put, 2 × call) to increase margin efficiency; required margin ≈₹3.58 L for the whole position.
- No adjustments are made; the trade is held until profit is realized, expiry, or a stop‑loss event occurs.
- Profit can be taken anytime the premium decays (e.g., after 7 days the trade showed ~1.9 % return).
- VIX level affects margin and premium: higher VIX → higher premium (more profit) but also higher margin requirement; lower VIX reduces both.
- If market moves sharply beyond the sold strikes, loss is theoretically unlimited (max‑loss = unlimited).
- The trader suggests locking profit when a reasonable portion (e.g., 50‑70 % of collected premium) is realized, but does not prescribe a fixed exit rule.
- The strategy works best for professionals who can monitor the position intermittently and are comfortable with unlimited downside.

## Niyam
- [twist/yes] Sell OTM Nifty Dec 2025 put at ~21,000 and OTM call at ~28,000 (≈6,000‑point width) using 2 lots each side; collect total premium ≈₹1.79 L | entry: Sell 2 × 21,000 put + sell 2 × 28,000 call on Dec 2025 expiry | exit: Take profit when premium decays to desired level (e.g., 50 % of collected premium) or at expiry if both strikes remain untouched | stop: Unlimited loss if market breaches either sold strike
- [known/yes] Do not adjust the short‑strangle; let it run unattended unless profit target is hit or a breach occurs | entry:  | exit:  | stop: 
- [known/no] Never leave a realized profit on the table; close or hedge the position as soon as a satisfactory profit level is reached | entry:  | exit: Close both legs when profit ≥ X % of collected premium (e.g., 50‑70 %) | stop: 
- [known/partly] Higher VIX increases premium and margin requirement; lower VIX reduces both – factor VIX when sizing the trade | entry:  | exit:  | stop: 
