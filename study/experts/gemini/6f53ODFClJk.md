# Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest
स्रोत: transcript: Trading with Groww [groq] · https://www.youtube.com/watch?v=6f53ODFClJk · Gemini ने पढ़ा 2026-12-05 01:09 UTC

## Point-by-point
- Video explains three VWAP‑based intraday strategies on Nifty Futures using 5‑minute candles.
- VWAP is reset each session and acts as a dynamic support/resistance level weighted by volume.
- Strategy 1: after the first 15 min (third 5‑min candle ending at 9:25 AM) take a long if that candle closes above VWAP, short if it closes below VWAP.
- Position is kept as long as price stays on the same side of VWAP; exit when a 5‑min candle closes on the opposite side of VWAP or at the forced cut‑off time 15:15 PM.
- Strategy 2: if the opening candle’s direction fails, wait for a reversal candle that closes on the opposite side of VWAP before entering; same exit rules as Strategy 1.
- Strategy 3 (briefly mentioned) links the two previous strategies by entering when VWAP is reclaimed after a weak opening move.
- Back‑test over six years (≈10 600 trades) shows ~70% of opening signals reverse quickly, but the ~30% that sustain generate ~4‑5× the total profit.
- Average losing trade lasts ~23 min; winning trades that survive >2 h contribute the bulk of net points.
- All positions are flat by 15:15 PM regardless of outcome.

## Niyam
- [new/yes] If the 9:25 AM (third 5‑min candle) closes above VWAP, go long at the candle close | entry: Long at close of 9:25 candle | exit: Close when a 5‑min candle closes below VWAP or at 15:15 PM forced exit | stop: VWAP cross acts as trailing stop; position closed on opposite‑side cross
- [new/yes] If the 9:25 AM (third 5‑min candle) closes below VWAP, go short at the candle close | entry: Short at close of 9:25 candle | exit: Close when a 5‑min candle closes above VWAP or at 15:15 PM forced exit | stop: VWAP cross acts as trailing stop; position closed on opposite‑side cross
- [new/yes] If the opening 9:25 candle closed below VWAP, wait for a 5‑min candle that closes above VWAP and then go long at that candle close | entry: Long at close of first 5‑min candle after opening that closes above VWAP | exit: Close when a 5‑min candle closes below VWAP or at 15:15 PM forced exit | stop: VWAP cross acts as trailing stop
- [new/yes] If the opening 9:25 candle closed above VWAP, wait for a 5‑min candle that closes below VWAP and then go short at that candle close | entry: Short at close of first 5‑min candle after opening that closes below VWAP | exit: Close when a 5‑min candle closes above VWAP or at 15:15 PM forced exit | stop: VWAP cross acts as trailing stop
- [new/yes] Flat all open positions at 15:15 PM regardless of profit or loss | entry: N/A | exit: Forced flat at 15:15 PM | stop: N/A
- [new/yes] Maintain a position only while price stays on the same side of VWAP; exit immediately when price crosses to the opposite side | entry: N/A (used as trailing stop rule) | exit: Close on first candle where price crosses VWAP to opposite side | stop: VWAP cross acts as dynamic stop
- [new/partly] Opening direction (first 15 min) fails in roughly 70 % of sessions; therefore treat opening VWAP signal as low‑reliability and prefer trades that survive beyond the initial 30 min | entry: N/A | exit: N/A | stop: N/A
