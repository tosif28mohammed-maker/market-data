# Nifty Positional Strategy using Bollinger Bands & Heikin‑Ashi (Sagar Sinha)
स्रोत: transcript: Sagar Sinha  [groq] · https://www.youtube.com/watch?v=4VMQaVoK8Rk · Gemini ने पढ़ा 2026-12-04 17:14 UTC

## Point-by-point
- Strategy is positional (daily) on Nifty Spot chart
- Uses default Bollinger Bands (20 period, 2 std dev)
- Upper band = short signal, lower band = long signal
- After a band touch, wait for an "alert candle" that closes entirely inside the band (no touch) – candle colour irrelevant
- Enter long at next candle open after a lower‑band‑touch + alert‑candle; enter short at next candle open after an upper‑band‑touch + alert‑candle
- Stop‑loss placed at the high (for short) or low (for long) of the alert candle
- First profit target is the opposite Bollinger Band (upper band for long, lower band for short)
- If price reaches opposite band, exit full position; if signal reverses before target, exit early
- Maximum 202 trades per calendar year
- If you have <10 min daily screen time, spend ~5 min after market close to decide next‑day trade (logical rule)

## Niyam
- [new/yes] Use default Bollinger Bands (20,2) on Nifty Spot daily chart; upper band = short zone, lower band = long zone | entry: band touch + next candle closes inside band (alert candle) then enter at next candle open | exit: price reaches opposite Bollinger Band or signal reverses | stop: high of alert candle for short, low of alert candle for long
- [new/yes] Maximum number of positional trades per year is 202 | entry: count trades | exit:  | stop: 
- [new/no] If you have <10 min daily screen time, allocate ~5 min after market close to decide next‑day trade | entry:  | exit:  | stop: 
- [new/yes] Do not trade if price touches a Bollinger Band but no alert candle forms (i.e., no candle closes inside band) | entry:  | exit:  | stop: 
- [new/yes] Place stop‑loss at the extreme of the alert candle (high for shorts, low for longs) | entry:  | exit:  | stop: high of alert candle for short, low of alert candle for long
- [new/yes] First profit target is the opposite Bollinger Band (upper band for longs, lower band for shorts) | entry:  | exit: price reaches opposite Bollinger Band | stop: 
- [new/yes] If signal reverses before reaching the opposite band (e.g., price re‑touches the entry band), exit the position immediately | entry:  | exit: signal reversal detected | stop: 
- [new/yes] Use Heikin‑Ashi candles (high‑candle variant) for the alert‑candle confirmation; colour of the candle is irrelevant | entry:  | exit:  | stop: 
