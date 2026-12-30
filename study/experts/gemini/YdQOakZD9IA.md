# Opening Range Breakout (ORB) Backtest Analysis
स्रोत: transcript: Trading Edge by PhonePe Invest · https://www.youtube.com/watch?v=YdQOakZD9IA · Gemini ने पढ़ा 2026-12-30 03:09 UTC

## Point-by-point
- ORB (Opening Range Breakout) strategy tested on Nifty Futures data (July 2020 - Nov 2026).
- Three entry methods tested: Direct Breakout (immediate entry), Retest (wait for pullback to range high/low), and Reversal (trade opposite to breakout).
- Exit rule: All trades closed at 3:15 PM.
- 15-minute timeframe ORB (Direct Breakout) emerged as the overall winner with 5,913 cumulative points over 6 years.
- Narrow range filter: ORB works best when the opening range is < 0.5% of the index value.
- RSI Filter: Adding an RSI > 55 filter for long breakouts and RSI < 45 for short breakouts significantly improves cumulative points and accuracy.
- 60-minute timeframe is best for 'Reversal' trades, showing higher accuracy (55.6%) and lower adverse excursion (47 points).
- 5-minute timeframe provides the highest 'Maximum Favorable Excursion' (91 points), making it suitable for aggressive traders looking for quick moves.
- Adverse Excursion: On average, trades move against the entry by 47-60 points before moving in the intended direction; plan stop-losses accordingly.

## Niyam
- [new/yes] 15-minute ORB Direct Breakout: Enter long/short when price closes outside the first 15-min candle range. | entry: Close of candle outside the 15-min range | exit: 3:15 PM | stop: Opposite end of the 15-min range
- [new/yes] 60-minute ORB Reversal: If breakout fails, take a position in the opposite direction. | entry: After breakout failure and reversal | exit: 3:15 PM | stop: Not specified (use range high/low)
- [new/yes] 5-minute ORB for quick momentum: Enter on breakout of first 5-min candle. | entry: Breakout of 5-min range | exit: 3:15 PM | stop: Opposite end of 5-min range
