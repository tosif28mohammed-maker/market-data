# 9:15 Nifty Strategy
स्रोत: transcript: Fin Tricks [groq] · https://www.youtube.com/watch?v=Av74JhFObSQ · Gemini ने पढ़ा 2026-12-09 00:15 UTC

## Point-by-point
- Strategy is applied exactly at market open (9:15 AM IST) on Nifty/Bank Nifty index futures or spot.
- Entry is taken on the first pull‑back after a gap‑up open, typically within 1‑2 seconds of the candle opening.
- Typical price move is a drop of 15‑35 points (≈25 points on average) within the first few seconds.
- Holding time is ultra‑short – 10‑15 seconds max, with an attempt to exit within 5 seconds if profit materialises.
- Lot size is kept very small (1‑2 lots) to limit risk because price can reverse in a split second.
- If the price moves back above the opening price or shows a reversal, the trader exits immediately, even at a small loss.
- The method relies on ultra‑low latency – fast internet and a broker that can place orders within 2 seconds.
- Back‑tested by the presenter with 98‑99 % success over a week‑long trial, but a single failure can wipe out the day’s profit if lot size is increased.
- No explicit stop‑loss level is set; the exit rule itself acts as a stop (exit as soon as price moves against).

## Niyam
- [new/yes] Enter on the first dip below the 9:15 AM opening price within 1‑2 seconds after market opens, on a gap‑up candle, targeting a 15‑35 point move downwards | entry: Buy (or sell) at the first price point below the opening price within 1‑2 seconds | exit: Close position within 5 seconds if profit ≥ 5 points or as soon as price reverses above entry level | stop: Immediate exit if price moves ≥ 5 points against entry within 2 seconds (implicit stop)
- [new/yes] Use a very small position size – 1‑2 lots per trade – when applying the 9:15 strategy | entry: N/A | exit: N/A | stop: N/A
- [new/no] Do not use the 9:15 strategy if internet connection latency exceeds 1 second or broker order latency exceeds 2 seconds | entry: N/A | exit: N/A | stop: N/A
- [new/yes] If the market after the 9:15 opening moves above the opening price (i.e., bullish reversal), exit immediately to limit loss | entry: N/A | exit: Close position as soon as price > opening price | stop: N/A
