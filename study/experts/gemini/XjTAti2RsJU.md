# Larry Connors RSI(2) Mean Reversion Strategy Test
स्रोत: transcript: Honest Tape · https://www.youtube.com/watch?v=XjTAti2RsJU · Gemini ने पढ़ा 2026-12-16 10:23 UTC

## Point-by-point
- Strategy uses a 2-period RSI mean reversion logic on index futures.
- Primary Long Setup: Index must be above its 200-day moving average (SMA).
- Entry Trigger: RSI(2) drops below 10.
- Exit Rule: Close position when price closes back above its 5-day moving average.
- Secondary Short Setup: Index must be below its 200-day moving average.
- Short Entry Trigger: RSI(2) rises above 90.
- The strategy's profitability is largely attributed to market 'beta' (uptrend tailwind) rather than the RSI signal itself.
- Statistical testing (t-statistic) showed the signal excess was not strong enough to be considered pure alpha.
- Testing methodology used 1-minute bar execution after daily signal to avoid look-ahead bias.

## Niyam
- [known/yes] Long: Index > 200-day SMA, RSI(2) < 10. Exit: Price closes > 5-day SMA. | entry: Next day market open after RSI(2) < 10 | exit: When price closes above 5-day SMA | stop: None
- [known/yes] Short: Index < 200-day SMA, RSI(2) > 90. | entry: Next day market open after RSI(2) > 90 | exit: Not specified (implied mean reversion) | stop: None
- [new/yes] Strip out market beta when evaluating strategy performance. | entry: N/A | exit: N/A | stop: N/A
