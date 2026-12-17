# Testing Larry Connors RSI 2 Period Trading Strategy on Forex Markets
स्रोत: transcript: The Transparent Trader · https://www.youtube.com/watch?v=UdlrPsbbR_s · Gemini ने पढ़ा 2026-12-17 18:16 UTC

## Point-by-point
- Larry Connors and Cesar Alvarez RSI-2 strategy tested on Forex daily timeframes from Jan 2008 to Jan 2022 with 6 pips round-trip cost included.
- Indicator setup: 200-period Simple Moving Average (SMA) on daily chart as main trend filter.
- Long trade filter: Price must close above the 200-period SMA.
- Short trade filter: Price must close below the 200-period SMA.
- RSI settings: Period changed from standard 14 to 2 (fast RSI).
- Entry rules: Go long at the open of the next bar when 2-period RSI closes below the oversold threshold (standard 10, optimized down to 5 or 20 depending on pair); go short at the open of the next bar when 2-period RSI closes above the overbought threshold (standard 90, optimized up to 85, 95, or 80 depending on pair).
- Stop-loss rule: Placed exactly at the 200-period SMA for both long and short trades.
- Exit rules: Exit long trades at the open of the next bar when RSI goes above 70; exit short trades at the open of the next bar when RSI goes below 30.
- Tested pairs with positive results after optimization: EUR/GBP, AUD/USD, and USD/JPY.

## Niyam
- [new/yes] Go long on Forex daily charts when price is above the 200 SMA and 2-period RSI closes below 10 (or optimized 5/20), exiting when RSI goes above 70, with stop-loss at the 200 SMA. | entry: Open of the next bar after 2-period RSI closes below oversold level (10, 5, or 20) while price is above 200 SMA | exit: Open of the next bar when 2-period RSI goes above 70 | stop: 200-period Simple Moving Average (SMA)
- [new/yes] Go short on Forex daily charts when price is below the 200 SMA and 2-period RSI closes above 90 (or optimized 85/95/80), exiting when RSI goes below 30, with stop-loss at the 200 SMA. | entry: Open of the next bar after 2-period RSI closes above overbought level (90, 85, or 95) while price is below 200 SMA | exit: Open of the next bar when 2-period RSI goes below 30 | stop: 200-period Simple Moving Average (SMA)
