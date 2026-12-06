# Best EMA + VWAP Strategy | Best Intraday Trading Strategy for NIFTY & BANKNIFTY
स्रोत: transcript: Trader CA Mohit [groq] · https://www.youtube.com/watch?v=900g8oVHg_Y · Gemini ने पढ़ा 2026-12-06 18:07 UTC

## Point-by-point
- Three indicators used: VWAP (high+low+close)/3, 9‑EMA (green), 21‑EMA (red)
- Timeframe is 1‑minute chart, intended for options scalping
- Call (long) entry requires price > VWAP, 9‑EMA > 21‑EMA, and a bullish engulfing candle that closes above the previous red candle’s high
- Put (short) entry requires price < VWAP, 9‑EMA < 21‑EMA, and a bearish engulfing candle that closes below the previous green candle’s low
- Stop‑loss is placed at the opposite extreme of the engulfing candle (below low for calls, above high for puts)
- Target is set at a 1:3 risk‑reward ratio relative to the stop distance
- Strategy claimed accuracy ≈60 %
- Do not trade when the three lines cross repeatedly (sideways market)
- Never ignore VWAP – only trade when price is on the correct side of VWAP
- Avoid trading between 11:00 am and 12:00 pm as it is often sideways

## Niyam
- [new/yes] Call entry: price above VWAP, 9‑EMA above 21‑EMA, and a bullish engulfing candle (green candle closing above prior red candle’s high); enter at candle close | entry: at close of bullish engulfing candle | exit: target at 1:3 R:R from entry (price = entry + 3*(entry‑stop)) | stop: below low of the bullish engulfing candle
- [new/yes] Put entry: price below VWAP, 9‑EMA below 21‑EMA, and a bearish engulfing candle (red candle closing below prior green candle’s low); enter at candle close | entry: at close of bearish engulfing candle | exit: target at 1:3 R:R from entry (price = entry - 3*(stop‑entry)) | stop: above high of the bearish engulfing candle
- [new/partly] Ignore trades when the three lines (VWAP, 9‑EMA, 21‑EMA) cross each other repeatedly, indicating a sideways market | entry:  | exit:  | stop: 
- [new/yes] Do not take any trade between 11:00 am and 12:00 pm as this period is identified as high‑sideways risk | entry:  | exit:  | stop: 
