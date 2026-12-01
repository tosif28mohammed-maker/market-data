# TradingView Screener: Find Breakout Stocks with High Volume (Step-by-Step guide)
स्रोत: transcript: Fynamics [groq] · https://www.youtube.com/watch?v=848X_rsinkA · Gemini ने पढ़ा 2026-12-01 08:38 UTC

## Point-by-point
- Video explains that price breakouts/breakdowns accompanied by unusually high volume are more effective.
- Shows BSC and Dixon Technologies examples where volume was 2‑5× normal and price moved sharply.
- Demonstrates how to build a custom TradingView stock screener that runs daily.
- Filters applied: Symbol type = Stock; Relative Volume >=5× (i.e., today’s volume at least 5 times the usual); Daily volume >100,000 shares; 10‑day average volume >100,000; 30‑day average volume >100,000; Market‑cap between 1,000 cr (10 bn) and 2,000 cr (200 bn); Price change >1% (or >1 point) on the day; optional fundamental filters (PE, PS, DE).
- The screener returns a list of stocks that satisfy all above; user then opens each chart, checks support‑resistance and decides if the setup fits short‑term, medium‑term or long‑term strategy.
- User saves the screener (named e.g., “FinaMix Large Volume Breakout”) for reuse each trading day after market close.
- No explicit entry, stop‑loss, target, position‑size, or time‑frame for the trade is given – only the candidate‑selection criteria are defined.

## Niyam
- [new/yes] Custom TradingView screener: symbol_type=stock; relative_volume>=5x; daily_volume>100k; avg_volume_10d>100k; avg_volume_30d>100k; market_cap 1000cr‑20000cr; price_change_percent>1%; optional PE/PS/DE filters | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
