# Hull Moving Average Strategy for Nifty
स्रोत: transcript: Lemonn · https://www.youtube.com/watch?v=z2Lydo9p7N4 · Gemini ने पढ़ा 2026-12-15 12:10 UTC

## Point-by-point
- Use TradingView and search for 'Hull Suite' indicator on Nifty.
- Change chart candles from standard candlesticks to Heikin Ashi candles.
- In indicator settings, remove 's hull' and 'bar color', and make 'm hull' darker and thicker.
- Change the Hull Moving Average period parameter from default 55 to 200 on the Hourly time frame.
- For futures trading: Go short on hourly close when M-Hull turns red; go long on hourly close when M-Hull turns green, reversing the previous position (stop-and-reverse with double quantity to close previous and open new).
- For options spread trading: Use monthly expiry only (avoid daily or weekly), trade only 100-strike intervals (avoid 50-strike intervals), use Out-of-The-Money (OTM) options only.
- For options credit/debit rule: Short option premium should be below ₹350; total combined spread credit should be between ₹90 and ₹120 (or up to ₹150 during high VIX). Example: Sell ₹200 call, buy ₹80 call for a ₹120 credit.
- Rollover rule for options: Trade current month expiry for the first 15 days, then roll over positions to the next month's expiry around the 15th-16th of the month.

## Niyam
- [new/yes] Trade Nifty futures on hourly Heikin Ashi chart using 200 Hull Moving Average (Hull Suite). Go short when M-Hull turns red on hourly close, and go long when it turns green on hourly close, using double quantity to reverse positions. | entry: Hourly close when M-Hull color changes (red for short, green for long) | exit: Opposite signal close (Stop and Reverse) | stop: Opposite M-Hull color close
- [new/yes] Trade Nifty OTM options spreads using 200 Hull Moving Average hourly signals on monthly expiries only (100-strike interval, max ₹350 premium on short leg, combined credit ₹90-120), rolling over on the 15th-16th of the month. | entry: M-Hull signal change with OTM option spread (bearish = sell OTM call + buy OTM call; bullish = sell OTM put + buy OTM put) | exit: Rollover on 15th-16th of month or opposite M-Hull signal | stop: Opposite M-Hull signal close
