# 9 and 15 EMA + VWAP Scalping Strategy
स्रोत: transcript: Trading icon Official [groq] · https://www.youtube.com/watch?v=0cWun7A4sUg · Gemini ने पढ़ा 2026-12-03 19:47 UTC

## Point-by-point
- Strategy combines 9‑EMA, 15‑EMA on a 5‑minute chart with VWAP on a 3‑minute chart to determine intraday direction.
- VWAP is used only to confirm market bias (price above VWAP = bullish, below = bearish).
- EMA9 and EMA15 must be touching or crossing; price should be near the EMA cluster before entry.
- A three‑candle pattern is required: 1) first candle near EMA cluster, 2) second candle strong with a small wick (wick ≤10% of candle range), 3) third candle strong with no opposite wick (bullish: close = high, bearish: close = low).
- Entry is taken at the close of the third candle on the 5‑minute chart.
- Stop‑loss is placed at the low of the entry candle for longs and at the high of the entry candle for shorts.
- Initial profit target is 2‑3 candles worth of move, but primary exit is when price breaks the high of the candle preceding entry (long) or the low (short).
- Typical position size is ~10 lots (≈₹16‑17 L capital) for scalping; adjust proportionally to account risk.
- Back‑test the complete setup on historical data before live use.
- Mental confidence and a clear pre‑trade plan are required – a logical prerequisite, not a numeric rule.

## Niyam
- [known/yes] Use VWAP on a 3‑minute chart to confirm market bias: price > VWAP → bullish bias, price < VWAP → bearish bias | entry:  | exit:  | stop: 
- [known/yes] Enter trade only when EMA9 and EMA15 on a 5‑minute chart are touching (distance ≤0.1% of price) and price is near the EMA cluster | entry:  | exit:  | stop: 
- [new/yes] Long entry: after EMA9/EMA15 touch and bullish bias, wait for three consecutive bullish candles on 5‑minute chart where 2nd candle wick ≤10% of range and 3rd candle close = high (no lower wick); enter at close of 3rd candle | entry: Close of 3rd bullish candle meeting wick criteria | exit: Break of high of candle preceding the 3‑candle pattern or target = 2‑3 candle moves | stop: Low of entry candle
- [new/yes] Short entry: after EMA9/EMA15 touch and bearish bias, wait for three consecutive bearish candles on 5‑minute chart where 2nd candle wick ≤10% of range and 3rd candle close = low (no upper wick); enter at close of 3rd candle | entry: Close of 3rd bearish candle meeting wick criteria | exit: Break of low of candle preceding the 3‑candle pattern or target = 2‑3 candle moves | stop: High of entry candle
- [known/yes] If price breaks the high of the candle preceding the entry (for long) or the low (for short), exit immediately | entry:  | exit: At break of prior candle high/low | stop: 
- [known/yes] Typical position size for this scalping setup is ~10 lots (≈₹16‑17 L total exposure); scale proportionally to account size and risk tolerance | entry:  | exit:  | stop: 
- [known/yes] Back‑test the complete EMA‑VWAP‑candle pattern on historical data before live deployment | entry:  | exit:  | stop: 
- [known/no] Do not execute the strategy unless you have a clear mental plan and confidence in the setup (psychological readiness) | entry:  | exit:  | stop: 
