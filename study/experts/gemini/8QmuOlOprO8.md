# A QQQ Trading Strategy With a 3.94 Profit Factor
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=8QmuOlOprO8 · Gemini ने पढ़ा 2026-12-12 11:07 UTC

## Point-by-point
- QQQ par RSI, EMA aur rolling VWAP ka combination use karke swing trading strategy banayi gayi hai.
- RSI(3) ka value 22 se kam hona chahiye taaki short-term oversold condition pata chale.
- 100-day EMA ka value 5 trading din pehle ki tulna me adhik hona chahiye taaki long-term uptrend confirm ho.
- QQQ apni 10-day rolling volume-weighted average price (VWAP) se kam se kam 1% neeche close hona chahiye.
- Entry agle din ke Open par li jati hai.
- Exit tab hoti hai jab RSI 55 se upar aa jata hai.
- Backtest results (1999 se September 2026): 215 trades, 3.94 profit factor, 78.6% win rate, aur max drawdown ~$10,943 (approx 10.9%).

## Niyam
- [new/yes] QQQ me long entry jab RSI(3) < 22, 100-day EMA > 5 days ago 100-day EMA, aur close < 10-day rolling VWAP - 1%; exit jab RSI > 55 | entry: Next day Open on conditions met | exit: When RSI rises above 55 | stop: Not explicitly mentioned (exit on RSI > 55)
