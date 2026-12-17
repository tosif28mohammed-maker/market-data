# Claude Just Changed Swing Trading Forever | Complete Setup Guide
स्रोत: transcript: marketfeed · https://www.youtube.com/watch?v=YKArOkJB1-8 · Gemini ने पढ़ा 2026-12-17 22:21 UTC

## Point-by-point
- Use Claude desktop app or Claude Code along with the India swing trader MCP connector/GitHub project to build, backtest, and run custom swing trading screeners locally on your desktop.
- Stock universe selection: Use Nifty 500 to cover large, mid, and small-cap stocks for swing trading setups.
- Timeframe configuration: Run swing trading entry and indicator rules on a weekly timeframe for a positional delivery-based strategy.
- Capital and Risk Parameters: Allocate a defined capital (e.g., ₹2,000,000), risk a fixed percentage per trade (e.g., 1%), set maximum open positions (e.g., 10 stocks), max total open risk (e.g., 10%), max concentration per stock (10%), and max stocks per sector (e.g., 3 stocks).
- Entry condition: Go long when the weekly price closes above the highest weekly close of the previous 26 weeks, combined with moving average filters.
- Exit and Stop Loss: Use indicator-based exits and defined stop-losses instead of fixed targets, with entries executed at the next week's open.

## Niyam
- [new/yes] Go long on Nifty 500 stocks on weekly timeframe when the week closes above the highest weekly close of the previous 26 weeks | entry: Next week's open | exit: Indicator-based exit | stop: Defined stop-loss based on strategy rules
