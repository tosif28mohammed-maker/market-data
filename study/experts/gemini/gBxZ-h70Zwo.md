# Larry Connors RSI-2 D1 Strategy - Part 3
स्रोत: transcript: Project Trade · https://www.youtube.com/watch?v=gBxZ-h70Zwo · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- Larry Connors RSI-2 strategy implementation using daily charts on forex currency pairs.
- Overbought short entry condition: RSI-2 reaches above 95 while price is below the 5-period moving average.
- Oversold long entry condition: RSI-2 drops below 5 while price is above the 5-period moving average.
- Conflict avoidance rule: If multiple valid signals occur simultaneously (e.g. AUD/USD and NZD/USD both giving short signals), compare the recent relative strength/weakness of the base currencies against a common reference pair (like AUD/NZD) on the current candle to select the weaker/stronger currency to trade.
- Position sizing using ATR: Risk 1% of total capital per 1x ATR value (using a 14-period ATR or similar reading), calculating standard lots based on the risk amount and stop distance.
- Exit rules for Larry Connors RSI-2 strategy: Exit when price crosses back across the 5-period moving average (closes below it for longs, or closes above it for shorts) or manually closed when conditions are met.

## Niyam
- [known/yes] Larry Connors RSI-2 Overbought Short Entry: Go short when RSI-2 goes above 95 and price is below the 5-period moving average on daily charts. | entry: Short when RSI-2 > 95 and price < 5-period moving average | exit: Exit when price closes above the 5-period moving average | stop: Managed via ATR volatility (e.g., 1x ATR or 5-period MA cross)
- [known/yes] Larry Connors RSI-2 Oversold Long Entry: Go long when RSI-2 drops below 5 and price is above the 5-period moving average on daily charts. | entry: Long when RSI-2 < 5 and price > 5-period moving average | exit: Exit when price closes below the 5-period moving average | stop: Managed via ATR volatility or 5-period MA cross
- [new/partly] Currency Selection Filter for Multiple Signals: When multiple currency pairs generate signals against the same quote currency, select the weaker/stronger asset by comparing their recent performance on the current daily candle. | entry: Take the trade on the currency pair showing greater weakness/strength on the decision day candle | exit: N/A | stop: N/A
- [known/yes] ATR-Based Risk Position Sizing: Risk exactly 1% of total capital per 1x Average True Range (ATR) value to compute standard lot size. | entry: Calculate position size = (Capital * 1% risk) / (ATR value * pip/point value) | exit: N/A | stop: N/A
