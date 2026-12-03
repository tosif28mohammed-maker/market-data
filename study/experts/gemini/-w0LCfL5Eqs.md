# The Most Powerful NIFTY Intraday Trading Strategy
स्रोत: transcript: The Trading School [groq] · https://www.youtube.com/watch?v=-w0LCfL5Eqs · Gemini ने पढ़ा 2026-12-03 18:23 UTC

## Point-by-point
- Strategy works on NIFTY 1‑hour candles; first candle of the day (9:15‑10:15 IST) is used to set initial high and low.
- After the first candle, wait for a "liquidity sweep" candle – any subsequent 1‑hour candle that breaches the first candle's high and then closes below it, or breaches the low and then closes above it.
- Enter at the close of the liquidity‑sweep candle, taking the opposite side of the sweep (short if price broke above high, long if price broke below low).
- Stop‑loss is placed at the extreme of the sweep candle (high for short, low for long) but never larger than 0.5 % of the NIFTY index (~120 points at 24,000).
- Two possible targets: (A) 1:2 risk‑reward (twice the distance from entry to SL) or (B) the opposite extreme of the first candle (low for short, high for long).
- Exit when either target is hit; if neither is reached, close at market close (3:30 PM).
- Position size should be calculated so that the monetary risk per trade does not exceed the 0.5 % index limit.
- No other market filters (gap, volatility, range) are required; the trade is purely based on the liquidity‑sweep concept.
- Back‑test on at least 500 trades (or ~5 years) and ignore NPNL trades when calculating win‑loss probability.
- Risk management rule: never risk more than 0.5 % of the index on a single trade; if calculated SL exceeds this, skip the trade.

## Niyam
- [new/yes] Mark high and low of the first 1‑hour candle of the trading day (9:15‑10:15 IST) as reference levels | entry:  | exit:  | stop: 
- [new/yes] Wait for a liquidity‑sweep candle after the first candle; sweep = candle that breaches the first candle's high and closes below it, or breaches low and closes above it | entry:  | exit:  | stop: 
- [new/yes] Enter at the close of the liquidity‑sweep candle, taking the opposite direction of the sweep (short if sweep broke above high, long if sweep broke below low) | entry: close of sweep candle | exit:  | stop: 
- [new/yes] Set stop‑loss at the extreme of the sweep candle (high for short, low for long) but cap SL at 0.5 % of NIFTY (~120 points at 24,000) | entry:  | exit:  | stop: high of sweep candle for short / low of sweep candle for long, max 0.5 % index
- [new/yes] Target A: 1:2 risk‑reward – price move equal to twice the SL distance from entry (downward for short, upward for long) | entry:  | exit: price reaches 1:2 target | stop: 
