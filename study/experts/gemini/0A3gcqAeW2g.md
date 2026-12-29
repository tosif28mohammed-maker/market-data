# Does the 2-Day RSI Work? Connors RSI(2) Strategy Backtested on 10 NSE Stocks
स्रोत: transcript: AlgoVend · https://www.youtube.com/watch?v=0A3gcqAeW2g · Gemini ने पढ़ा 2026-12-29 16:41 UTC

## Point-by-point
- Connors 2-day RSI Strategy backtested on 10 large NSE stocks over 9 years across two windows (Dec 2017 to May 2022 and June 2022 to Nov 2026).
- Entry condition: Buy when the 2-day RSI falls below 10 and the share price is above its 200-day simple moving average.
- Exit condition: Sell when the share closes above its 5-day moving average, or hit stop-loss.
- Position sizing and risk management used in backtest: 10 lakh rupees capital, 1% of the account risked per trade, and a stop-loss set at 15% under the close that gave the signal.
- Alternative variant tested 1: Buying at a deeper level when 2-day RSI is under 5.
- Alternative variant tested 2: Buying at a shallower level when 2-day RSI is under 25.
- Alternative variant tested 3: Removing the 200-day moving average filter.
- Alternative variant tested 4: Selling when 2-day RSI rises over 70.
- Alternative variant tested 5: Standard 14-day RSI under 30 with the same 200-day filter and 5-day average exit.

## Niyam
- [known/yes] Buy when 2-day RSI is under 10 and share price is above its 200-day moving average, and sell when share closes above its 5-day moving average with 15% stop-loss | entry: Next session open when 2-day RSI < 10 and price > 200-day moving average | exit: Next session open when share closes above its 5-day moving average | stop: 15% under the close that gave the signal
- [new/yes] Take long position when 2-day RSI falls below 5 and share price is above its 200-day moving average | entry: Next session open when 2-day RSI < 5 and price > 200 DMA | exit: Next session open when share closes above its 5-day moving average | stop: 15% under signal close
- [new/yes] Take long position when 2-day RSI falls below 25 and share price is above its 200-day moving average | entry: Next session open when 2-day RSI < 25 and price > 200 DMA | exit: Next session open when share closes above its 5-day moving average | stop: 15% under signal close
- [new/yes] Take long position when 2-day RSI falls below 10 without the 200-day moving average filter | entry: Next session open when 2-day RSI < 10 | exit: Next session open when share closes above its 5-day moving average | stop: 15% under signal close
- [new/yes] Exit long position when 2-day RSI rises above 70 instead of 5-day moving average close | entry: Next session open when 2-day RSI < 10 and price > 200 DMA | exit: Next session open when 2-day RSI > 70 | stop: 15% under signal close
