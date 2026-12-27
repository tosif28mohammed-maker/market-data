# NIFTY INTRADAY OPTION SELLING EXPIRY STRATEGY
स्रोत: transcript: StockShodh · https://www.youtube.com/watch?v=A2FWodh_2L4 · Gemini ने पढ़ा 2026-12-26 22:39 UTC

## Point-by-point
- Execute only on Nifty expiry day as an intraday option selling strategy.
- Use Nifty spot chart with 15-minute timeframe to mark the opening range (ORB high and low of the first two candles: 9:15-9:30 and 9:30-9:45).
- Determine the trend of the day based on the 15-min ORB breakout: if high breaks on closing basis, trend is bullish (take put trades); if low breaks on closing basis, trend is bearish (take call trades).
- Once trend is identified, switch to a 3-minute timeframe chart on Nifty spot.
- Apply Bollinger Bands indicator with default settings on the 3-minute timeframe.
- For a bearish trend day (ORB low broken): wait for a 3-minute candle to close entirely above the upper Bollinger Band, mark the low of that trigger candle, and enter a short position by selling the At-The-Money (ATM) Call option when price breaks below that trigger low.
- For a bullish trend day (ORB high broken): wait for a 3-minute candle to close entirely below the lower Bollinger Band, mark the high of that trigger candle, and enter a short position by selling the At-The-Money (PUT) option when price breaks above that trigger high.
- Hedge the short option position by buying a cheap out-of-the-money (OTM) option (e.g., around Rs 1 to Rs 2 premium) to obtain margin benefits.
- Set a stop-loss order at 120% of the sold option's premium value.
- No intraday adjustments required; hold the single trade until target/expiry with no manual intervention.

## Niyam
- [new/yes] On Nifty expiry day, use 15-min ORB to set trend, switch to 3-min Bollinger Bands, sell ATM option on band rejection with 120% premium stop-loss and a cheap OTM hedge | entry: Sell ATM Call if 15-min ORB low is broken and a 3-min candle closes above upper Bollinger Band followed by a break below that candle's low; sell ATM Put if 15-min ORB high is broken and a 3-min candle closes below lower Bollinger Band followed by a break above that candle's high | exit: Hold till end of day expiry or stop-loss hit | stop: 120% of sold option premium
