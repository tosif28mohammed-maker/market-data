# Turnaround Tuesday Trading Strategy (Trading Rules & Backtest)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=HClGJJgzv4U · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Turnaround Tuesday seasonal effect strategy ka backtest aur rules bataye gaye hain jismein Monday ki directional movement ka reversal Tuesday ko trade kiya jata hai.
- Rule: Agar aaj Monday hai aur close price pichle din (Friday) ke close se kam hai (yani Monday down day hai), toh Monday ke close par buy karein.
- Exit Rule: Jab close price pichle din ke high se zyada ho jaye, ya fir maximum 5 trading days complete ho jayein, tab exit/sell karein.
- Backtest SPY (S&P 500 ETF) par kiya gaya hai, jismein annual return 10.6% aur max drawdown 24% tak dekha gaya, jabki 76% time cash mein rehte hain.

## Niyam
- [new/yes] Buy at the close on Monday if Monday's close is lower than Friday's close, and exit when close is higher than yesterday's high or after 5 trading days | entry: Buy at Monday's close if Monday close < Friday close | exit: Sell when close > yesterday's high OR after 5 trading days | stop: number nahi diya
