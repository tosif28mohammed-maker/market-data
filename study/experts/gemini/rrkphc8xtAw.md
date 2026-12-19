# Nifty Futures Trading Strategy using Renko Charts and EMA
स्रोत: transcript: Nifty Learning with Brijesh · https://www.youtube.com/watch?v=rrkphc8xtAw · Gemini ने पढ़ा 2026-12-19 15:43 UTC

## Point-by-point
- Use Renko charts (brick charts) instead of traditional candlestick charts to eliminate time-based noise and capture price-driven trends.
- Set Renko brick size to 15 points for Nifty 50 on an hourly or customizable timeframe, meaning a new brick prints only after a 15-point directional price movement.
- Apply a 5-day Exponential Moving Average (EMA) on the Renko chart as a trend and entry filter.
- Short Entry Setup: After a prior bullish phase, when 3 consecutive red Renko bars close, execute a short trade on the close of the 3rd red bar.
- Long Entry Setup: After a prior bearish phase, when 3 consecutive green Renko bars close above the 5-day EMA, execute a long trade on the close of the 3rd green bar.
- Exit / Reverse Setup: Exit short and go long when 3 consecutive green bars form and close above the 5-day EMA; exit long and go short when 3 consecutive red bars form.
- Risk Management / Hedging Rule for Futures: Never trade futures naked; always hedge by buying an At-The-Money (ATM) Put option when going long on futures, or buying an At-The-Money (ATM) Call option when going short on futures.

## Niyam
- [new/yes] Nifty Renko 15-point brick short entry: Enter short futures when 3 consecutive red Renko bars close after a prior uptrend. | entry: Close of the 3rd consecutive red Renko bar | exit: When 3 consecutive green Renko bars form | stop: Managed via hedging (ATM Put buy on long, ATM Call buy on short) or trend reversal exit
- [new/yes] Nifty Renko 15-point brick long entry: Enter long futures when 3 consecutive green Renko bars close above the 5-day EMA after a prior downtrend. | entry: Close of the 3rd consecutive green Renko bar above 5-day EMA | exit: When 3 consecutive red Renko bars form | stop: Managed via hedging (ATM Put buy on long futures)
