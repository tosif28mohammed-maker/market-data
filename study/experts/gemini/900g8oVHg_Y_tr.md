# Best EMA + VWAP Strategy | Best Intraday Trading Strategy for NIFTY & BANKNIFTY
स्रोत: transcript: Trader CA Mohit [groq] · https://www.youtube.com/watch?v=900g8oVHg_Y · Gemini ने पढ़ा 2026-12-07 22:48 UTC

## Point-by-point
- Strategy uses three indicators only: VWAP, 9‑EMA, 21‑EMA on a 1‑minute chart
- Applies to any index or stock (NIFTY, BANKNIFTY, SENSEX etc.)
- Call entry: price > VWAP, 9‑EMA > 21‑EMA, current candle is bullish engulfing of previous red candle
- Put entry: price < VWAP, 9‑EMA < 21‑EMA, current candle is bearish engulfing of previous green candle
- Stop‑loss placed at the low of the entry candle for calls and at the high of the entry candle for puts (risk‑reward 1:3)
- Target set at 3× risk distance from entry (approx. 1:3 RR)
- Ignore trades when the three lines (VWAP, 9‑EMA, 21‑EMA) are crossing repeatedly – indicates sideways market
- Do not take any trade between 11:00 AM and 1:00 PM as that period often shows high sideways activity
- Do not sell naked OTM options between 3:00 PM and 3:30 PM (UT)
- Claimed accuracy ~60% when all rules are followed

## Niyam
- [new/yes] Use 1‑minute chart with VWAP, 9‑EMA (green) and 21‑EMA (red) | entry:  | exit:  | stop: 
- [new/yes] Call entry when price > VWAP, 9‑EMA > 21‑EMA and current candle is bullish engulfing of previous red candle | entry: Buy call option at market on the bullish engulfing candle close | exit: Target at 3× risk; stop‑loss at low of entry candle | stop: Low of bullish engulfing candle
- [new/yes] Put entry when price < VWAP, 9‑EMA < 21‑EMA and current candle is bearish engulfing of previous green candle | entry: Buy put option at market on the bearish engulfing candle close | exit: Target at 3× risk; stop‑loss at high of entry candle | stop: High of bearish engulfing candle
- [new/yes] Set stop‑loss at the opposite extreme of the engulfing candle and aim for 1:3 risk‑reward | entry:  | exit: Target = entry price ± 3× (entry‑stop distance) | stop: 
- [new/no] Ignore trade when VWAP, 9‑EMA and 21‑EMA cross each other repeatedly (sideways market) | entry:  | exit:  | stop: 
- [new/no] Do not trade between 11:00 AM and 1:00 PM as market tends to be sideways | entry:  | exit:  | stop: 
- [new/no] Do not sell naked OTM options between 3:00 PM and 3:30 PM | entry:  | exit:  | stop: 
