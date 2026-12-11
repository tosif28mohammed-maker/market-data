# 200 Day Moving Average Strategy Tested: 15 Versions, 7 Markets
स्रोत: transcript: Hard Numbers · https://www.youtube.com/watch?v=qoA4FuTNsiA · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- 200-day moving average (approximately 10 months of trading days) tested across 7 markets (S&P 500, NASDAQ, Nikkei, Japan fund, gold, long treasuries, SNP index) and 15 variations.
- Classic rule daily check over 33 years: compounds at 8.2% a year vs 10.9% for buy and hold; in the market 75% of the time, switches 215 times.
- Slower version used by quantitative managers: checks the 200-day moving average line once a month instead of every day, giving up less than 1% a year in growth while cutting the worst drawdown in half and trading only 43 times in 33 years.
- Shorter averages like the 50-day moving average perform poorly, losing 7% a year due to whipsaws.
- Adding a 3% band around the moving average helps reduce small wiggles and false triggers.
- During volatile downtrends (1/5th of all days), the 200-day moving average rule earns 9% a year over buy and hold; in volatile uptrends (1/3rd of all days), it loses 13% a year.

## Niyam
- [known/yes] 200-day moving average monthly check strategy: check price against 200-day moving average once a month, buy/hold when price is above, exit to cash when price is below | entry: When monthly check shows price is above the 200-day moving average | exit: When monthly check shows price is below the 200-day moving average | stop: Number nahi diya
- [new/yes] 200-day moving average with 3% band filter to avoid whipsaws around the moving average line | entry: When price crosses 3% above the 200-day moving average band | exit: When price crosses 3% below the 200-day moving average band | stop: Number nahi diya
