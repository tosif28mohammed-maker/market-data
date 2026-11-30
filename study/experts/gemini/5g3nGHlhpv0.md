# Intraday Short Strategy on Nifty (15‑min) – 1:3 RRR
स्रोत: transcript: TradBuilder [groq] · https://www.youtube.com/watch?v=5g3nGHlhpv0 · Gemini ने पढ़ा 2026-11-30 21:34 UTC

## Point-by-point
- Strategy is intraday, short‑only on Nifty index using 15‑minute candles
- Identify two consecutive candles of opposite colours and mark their high and low as a range
- Enter short when the next candle closes below the low of that range
- Stop‑loss is placed at the high of the range
- Target is set at 1:3 risk‑reward (three times the distance between entry and stop)
- If neither SL nor target is hit, close the position at market close (≈3:15 PM) or after a maximum of two candles
- Only short setups are taken; long setups are ignored even if they meet the colour‑combo condition
- Back‑tested on 54 days (399 trades) with average +6.18 points per trade and total +463 points
- Logical observation: genuine market momentum shows up within 1‑2 candles, hence the two‑candle max‑wait rule

## Niyam
- [new/yes] Two consecutive 15‑min candles must have opposite colours (red then green or green then red); mark the high and low of these two candles as the trade range | entry:  | exit:  | stop: 
- [new/yes] If the immediate next 15‑min candle closes below the low of the marked range, enter a short position at that candle’s close (rounded) | entry: short at close of candle that breaks below range low | exit:  | stop: 
- [new/yes] Place stop‑loss at the high of the previously marked range (the high of the two‑colour candles) | entry:  | exit:  | stop: range high
- [new/yes] Set profit target at three times the risk (1:3 RRR); target = entry – 3 × (entry‑SL) points | entry:  | exit: target price calculated as above | stop: 
- [new/yes] Hold the trade for a maximum of two subsequent 15‑min candles; if neither SL nor target is hit, close at end of day (≈3:15 PM) | entry:  | exit: close at end of day or after two candles if no SL/target | stop: 
- [new/yes] Only short trades are taken; ignore any long setups even if they meet the colour‑combo condition | entry:  | exit:  | stop: 
- [new/yes] Apply the above rules exclusively on a 15‑minute chart of the Nifty index (or Nifty futures) | entry:  | exit:  | stop: 
- [new/yes] If neither stop‑loss nor target is hit by market close (around 3:15 PM), exit the position at the closing price | entry:  | exit: close at market close if no SL/target | stop: 
- [known/no] Back‑test results: 54 days, 399 trades, average +6.18 Nifty points per trade, total +463 points | entry:  | exit:  | stop: 
- [new/no] Logical observation: genuine market momentum, when present, will manifest within one to two candles; therefore limit waiting period to two candles after entry | entry:  | exit:  | stop: 
