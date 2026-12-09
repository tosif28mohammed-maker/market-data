# MTF Swing Trading Strategy (Priyank Sharma)
स्रोत: transcript: HOLD with Priyank Live [groq] · https://www.youtube.com/watch?v=Aq8_xZAFj0Q · Gemini ने पढ़ा 2026-12-09 00:15 UTC

## Point-by-point
- Strategy is called MT​F (Multi‑Time‑Frame) Swing Trading and is meant for swing, intraday and even full‑time traders who cannot watch charts all day
- Uses three fixed time‑frames: weekly chart to gauge market psychology, daily chart for stock selection and 15‑minute chart for entry execution
- Only candlestick charts are to be used – line or Heikin‑Ashi charts are explicitly rejected
- Typical swing duration is 2‑4 days for most trades; occasional trades may extend to 1‑2 weeks
- Entry logic is based on a ‘trap’ concept: when price breaks below the prior week’s low and then reverses back above that level, a long entry is taken on the 15‑minute chart
- Stop‑loss is placed immediately after entry (exact placement not quantified) and a target is set such that the trade usually resolves within the 2‑4 day window
- Position sizing is not specified in the excerpt
- No explicit EMA, RSI or volume thresholds are given

## Niyam
- [known/yes] Use weekly chart to assess market psychology, daily chart for stock selection and 15‑minute candlestick chart for entry execution | entry: N/A | exit: N/A | stop: N/A
- [known/yes] Hold swing trades for 2‑4 days on average; occasional trades may last up to 1‑2 weeks | entry: N/A | exit: N/A | stop: N/A
- [known/yes] Use only candlestick charts (green for bullish, black for bearish) for analysis; do not use line or Heikin‑Ashi charts | entry: N/A | exit: N/A | stop: N/A
- [new/no] Trap entry: when price falls below the previous week’s low and then re‑enters above that low on the 15‑minute chart, take a long entry | entry: price crosses above prior week low after a breach | exit: target/stop‑loss as per usual swing trade (see rule 2) | stop: place stop‑loss below entry (exact level not specified)
