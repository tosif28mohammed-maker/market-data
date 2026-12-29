# 200-Day Moving Average Trading Strategy (Backtest)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=ffrENBucPwY · Gemini ने पढ़ा 2026-12-28 23:29 UTC

## Point-by-point
- S&P 500 ya kisi bhi universal market ke liye 200-day moving average (200 DMA) crossover strategy ka backtest 1960 se ab tak ke 187 trades par kiya gaya hai.
- Entry Rule: Jab index ya asset ka closing price 200-day moving average ke upar (above) close ho, tab buy/long position banayein.
- Exit Rule: Jab index ya asset ka closing price 200-day moving average ke neeche (below) close ho, tab sell/exit karein.
- Backtest results: CAGR 6.7% (bina reinvested dividends ke), jabki buy-and-hold ka CAGR 7.1% hai.
- Performance metrics: Prati trade ausat labh (average profit per trade) 2.5% hai, aur maximum drawdown 28% hai (jabki buy-and-hold ka drawdown 56% hai).
- Market adjustment logic: Agar bazaar strong uptrend mein ho, toh trend pakadne ke liye chhote moving average ka upyog kar sakte hain; downtrend mein shor (noise) kam karne ke liye lambe moving average ka upyog kar sakte hain.

## Niyam
- [known/yes] Execute long position on S&P 500 or any universal index when daily closing price crosses above the 200-day moving average, and exit when price closes below it. | entry: Buy when daily close is above 200 DMA | exit: Sell/Exit when daily close is below 200 DMA | stop: No explicit stop loss other than closing below 200 DMA
