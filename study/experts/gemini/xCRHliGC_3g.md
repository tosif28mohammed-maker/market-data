# Larry Connors RSI-2 D1 Strategy - Full
स्रोत: transcript: Project Trade · https://www.youtube.com/watch?v=xCRHliGC_3g · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Strategy developed by Larry Connors and Cesar Alvarez using 200 SMA for trend filter, 2-period RSI for overbought/oversold entry, 5 SMA for exit, and 14-period ATR for position sizing.
- Trend filter: 200-period Simple Moving Average on daily chart. Price above 200 SMA = Long/Buy trades only; Price below 200 SMA = Short/Sell trades only.
- Entry filter & trigger: 2-period RSI. For Buy trades: Price must be above 200 SMA and 2-period RSI must close below 5. For Sell trades: Price must be below 200 SMA and 2-period RSI must close above 95.
- Exit strategy: No fixed stop-loss used. Exit occurs when price closes beyond the 5-period Simple Moving Average (i.e., close above 5 SMA for long trades, close below 5 SMA for short trades).
- Position sizing & Risk management: Risk 1% of total account capital per 1 times ATR (14-period Average True Range) value, without using a fixed price stop-loss.
- Timeframe and Universe: Daily timeframe across 28 forex major and minor pairs (8 individual currencies: USD, CAD, GBP, EUR, CHF, JPY, AUD, NZD). Maximum 1 open trade per individual currency at a time.
- Currency selection rule for conflicting signals: If multiple pairs involving the same base/quote currency give simultaneous signals, choose the weaker/stronger currency pair based on the most recent daily candle performance.
- Backtest results and observation: Tested across 10 trades over 49 days on forex pairs, resulting in 4 winners and 6 losers, with a net loss of 464.97 starting from $9,119.22.

## Niyam
- [known/yes] Daily 200 SMA trend filter with 2-period RSI extreme overbought/oversold entries and 5 SMA close exit without stop loss | entry: For Buy: Close above 200 SMA and 2-period RSI < 5. For Sell: Close below 200 SMA and 2-period RSI > 95. | exit: For Buy: Price closes above 5-period SMA. For Sell: Price closes below 5-period SMA. | stop: Number nahi diya (No stop loss used)
