# Simple ADX Trading Strategy Backtest
स्रोत: transcript: Trading Steady · https://www.youtube.com/watch?v=LHPEr_oxTaY · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Directional Movement Index (DMI) indicator ka upyog kiya jata hai jisme 3 lines hoti hain: ADX line, Plus DI (+DI), aur Minus DI (-DI).
- Base strategy me DI Crossover (jaise +DI ka -DI ke upar cross karna) ko hata kar sirf ADX > 25 ka upyog karne par behtar results aaye.
- Stop-loss ke liye Swing Low ke sthaan par ATR (Average True Range) ka upyog karne par backtest me badlaav dekhe gaye; 1.5 times ATR stop-loss sabse behtar perform kiya.
- Take-profit ko stop-loss (1.5x ATR) ke 3.5 times par set karne se annual return 112% tak pahuncha.
- 200 EMA aur RSI (70 se kam) filters ko add karne se annual return thoda kam hua lekin draw-down me sudhar dekha gaya kyunki 200 EMA ek trend filter ka kaam karta hai.
- Hourly data par strategy ne behtar perform kiya jabki daily candles par trading frequency kam hone ke karan annual returns kam ho gaye.

## Niyam
- [new/yes] Go long when ADX is above 25 without requiring DI crossovers, using 1.5x ATR stop-loss and 3.5x ATR take-profit | entry: Buy at the open of the next candle when ADX is greater than 25 | exit: Take profit at 3.5 times the stop-loss distance | stop: 1.5 times ATR (Average True Range)
- [new/yes] Add a 200 EMA trend filter to the ADX strategy to reduce portfolio drawdown | entry: Buy when ADX > 25 and price is above the 200 EMA | exit: Take profit at 3.5x ATR | stop: 1.5x ATR
