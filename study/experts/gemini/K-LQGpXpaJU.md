# Linda Raschke's Breakout and Holy Grail Strategy Backtest on Gold
स्रोत: transcript: Axe Labs · https://www.youtube.com/watch?v=K-LQGpXpaJU · Gemini ने पढ़ा 2026-12-20 14:42 UTC

## Point-by-point
- Linda Raschke session breakout strategy uses the first 60 minutes after a session opening to set a high and low range.
- For Gold, session openings used are London at 8:00 AM and New York at 1:30 PM UK time.
- Entry rule: Place stop orders to buy above the top of the first hour range or sell below the bottom of the first hour range. First break only, one trade per session.
- Invalidation: If both sides (high and low) break inside the same 5-minute candle, take no trade.
- Stop loss rule: Place the stop on the opposite side of the first hour range.
- Holding rule: If a trade is profitable at the end of the day, hold it for another day or two; if not, close it as a day trade.
- Exit options tested: Small target (half of the Average Daily Range / ATR), big target (three times the daily range), trailing stop, or holding rule with no fixed target.
- Rhythm filter test: Taking only buy trades after two down days and only sell trades after two up days made the strategy worse.
- Holy Grail setup: Strong trend with ADX above 30 on the hourly chart, price pulls back to the 20-period moving average, buy above that candle, and aim for the last high.

## Niyam
- [new/yes] Gold session opening breakout using the first 60-minute range of London (8:00 AM) or New York (1:30 PM UK time) sessions with stop orders on both sides | entry: Buy stop order above the high of the first 60 minutes of the session or sell stop order below the low of the first 60 minutes | exit: Exit using a big target (3x daily range), small target (0.5x ATR), trailing stop, or holding rule if profitable at day end | stop: On the opposite side of the first hour range
- [new/yes] Holy Grail pullback strategy using ADX above 30 and price pullback to the 20-period moving average on hourly charts | entry: Buy above the pullback candle when price touches the 20-period moving average | exit: Aim for the last swing high | stop: Number not given
