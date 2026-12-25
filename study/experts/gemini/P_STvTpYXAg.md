# Laguerre RSI Algo Trading Strategy (Rules and Backtest)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=P_STvTpYXAg · Gemini ने पढ़ा 2026-12-25 15:54 UTC

## Point-by-point
- Laguerre RSI was created by John Ehlers as an advanced, smoother, faster, and more responsive alternative to the classic RSI to reduce noise and whipsaws.
- It uses a parameter called 'gamma' to control reaction speed: a low gamma makes it fast, while a high gamma makes it slower and smoother.
- The calculation involves four intermediate values (L0, L1, L2, L3) filtering sequentially, converting movements into a 0 to 1 value range.
- Backtest results on the S&P 500 from 1993 to present: 519 trades, average gain of 0.4% per trade, win rate of 61%, and max drawdown of 21%.
- Pros include being smoother/faster than classic RSI, working in both trending and mean-reverting markets; cons include subjective gamma choice and vulnerability in choppy markets if used alone.

## Niyam
- [new/yes] Buy S&P 500 at the close when the Laguerre RSI reaches 0 and exit after exactly two trading days | entry: Buy at market close when Laguerre RSI equals 0 | exit: Sell / exit after 2 trading days at the close | stop: number nahi diya
