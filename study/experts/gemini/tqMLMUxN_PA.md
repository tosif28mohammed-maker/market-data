# A Swing Trading Strategy That Works Like Magic | 2026 | Trade With Books
स्रोत: transcript: Vikas Agrawal  · https://www.youtube.com/watch?v=tqMLMUxN_PA · Gemini ने पढ़ा 2026-12-26 22:39 UTC

## Point-by-point
- Relative Strength (RS) concept: Compare individual stock or sector performance against the benchmark index (Nifty 50) starting from a major market reversal/fall date (e.g., 3rd August reference point).
- Market Logic: During market corrections, weak hands panic-sell, creating supply. If a stock does not fall or holds its ground during index declines, institutional/buyer demand is absorbing the supply, indicating underlying relative strength.
- Manual Check Method: Measure Nifty's percentage return from a major market bottom/reversal date to current date over N working days (e.g., 71 bars/days, 1.5% return), and filter stocks that have given higher returns than Nifty over the same period.
- TradingView RS Indicator: Use 'Relative Strength of Stock by Bharat Trader' indicator set to the exact number of bars/days (e.g., period = 71) from the reference major reversal date. Look for stocks staying above the zero line (outperforming Nifty).
- Chartink Screener Setup Criteria: 1) Market Cap greater than Rs 1,000 crores (customizable), 2) RSI greater than 50 for momentum, 3) Supertrend (10, 3) positive on daily chart, 4) Stock return greater than Nifty's percentage return over the N-day period from reference date.
- Dynamic Screener Adjustments: When checking a few days later (e.g., +4 days making it 75 days), update the number of days in 'End Days Ago' and substitute Nifty's updated return percentage in the Chartink query.
- Entry Setup: Identify stocks crossing above the zero line on the RS indicator or breaking out after consolidation (e.g., MSTC around 600 on 9th November).
- Stop Loss Placement: Place stop loss below the last swing low / base support from where the stock took support.
- Exit / Trailing Strategy for Short-Term: Use Exponential Moving Average (EMA). For very short-term, exit when price closes below 5 EMA. For slightly longer swing holding, exit or trail when price closes below 21 EMA (or use 21 EMA dips for secondary buying opportunities).

## Niyam
- [new/yes] Scan and buy stocks that outperform Nifty's percentage return from a major market swing-low date over the exact number of elapsed working days, combined with Market Cap > 1000 Cr, RSI > 50, and Supertrend (10,3) positive. | entry: When stock appears in the relative strength screener and gives a buy signal / crosses above the zero line on the RS indicator | exit: Exit when price closes below 5 EMA (very short-term) or 21 EMA (swing holding), or when RS line trends downward | stop: Below the last base support low / swing low
