# Directional option selling | Hedged Option Selling | Rule based strategy | nifty option selling p6
स्रोत: transcript: Neu Markets [groq] · https://www.youtube.com/watch?v=9Q-cNE-mi2E · Gemini ने पढ़ा 2026-12-08 06:11 UTC

## Point-by-point
- Calculator Channels indicator is used to detect market direction; a slope greater than 30° after a consolidation indicates a directional move.
- Entry is taken at the close of the breakout candle that breaks the channel top (bullish) or bottom (bearish). Example given: 10:15 am on 12 Aug when the candle closed.
- Stop‑loss is placed at the channel top for bullish trades (or channel bottom for bearish) or at the high/low of the breakout candle if the candle is large.
- Exit is triggered when profit reaches roughly 85% of the maximum possible return of the spread, when the stop‑loss is hit, or at any time before expiry (profit‑lock or roll‑over).
- A ratio‑spread position is used: buy 1 lot 50 points OTM, sell 2 lots 250 points OTM, and buy another 1 lot 50 points OTM, giving a risk‑reward of about 1:3.5.
- Expiry selection: use the current Nifty option expiry only if more than 3 days remain; otherwise move to the next expiry (typically 3‑4 days out).
- Position size is calibrated to a margin of ~₹10 lakhs; the described spread costs about 2‑3% of that margin if the stop‑loss is hit.
- The strategy is described as fully directional; it should not be used when the market is non‑directional (the creator recommends separate non‑directional strategies for such periods).

## Niyam
- [new/yes] Use Calculator Channels indicator; when its slope >30° after a consolidation, treat market as directional and look for breakout candle | entry: N/A | exit: N/A | stop: N/A
- [new/yes] Enter at the close of the breakout candle that closes above the channel top for a bullish trade or below the channel bottom for a bearish trade | entry: At candle close (e.g., 10:15 am on 12 Aug) when breakout condition is met | exit: When profit reaches ~85% of max spread return, when stop‑loss is hit, or before expiry (profit lock/roll) | stop: Place stop‑loss at channel top (bullish) or channel bottom (bearish); if candle is large, use candle high/low
- [new/yes] Use a 1:2:1 ratio spread: buy 1 lot 50 points OTM, sell 2 lots 250 points OTM, buy 1 lot 50 points OTM (same side) | entry: Simultaneous with breakout entry | exit: As per profit‑target or stop‑loss rules | stop: As per channel‑top/bottom rule; loss limited to ~1‑2% of margin
- [new/yes] Select expiry only if >3 days remain; otherwise use next expiry (typically 3‑4 days out) | entry: When signal occurs | exit: Before expiry as per profit/stop rules | stop: N/A
- [new/yes] Exit when cumulative profit reaches ~85% of the maximum possible return of the spread | entry: N/A | exit: At ~85% of max spread profit | stop: N/A
