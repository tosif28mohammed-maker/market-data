# How to Backtest a Trading Strategy on Tradingview
स्रोत: transcript: TradingLab · https://www.youtube.com/watch?v=OwvElpGjLKI · Gemini ने पढ़ा 2026-12-12 12:02 UTC

## Point-by-point
- TradingView par Pine Editor ka use karke custom moving average crossover strategy ko code karna aur historical data par backtest chalana sikhaya gaya hai.
- 20-day aur 50-day Exponential Moving Average (EMA) ka use karke simple crossover strategy banayi gayi hai jisme close price ko reference banaya jata hai.
- Strategy entry aur exit ke liye built-in Pine Script functions jaise `strategy.entry`, `strategy.long`, `strategy.short`, aur `strategy.close` ka use kiya jata hai.
- Backtest ki time period ko restrict karne ke liye `timestamp` function aur conditional `time` filters ka use karke specific start aur end dates set ki ja sakti hain.
- Chart par indicators ko dekhne ke liye `plot` function ka use kiya jata hai aur main price chart par overlay karne ke liye `overlay = true` set kiya jata hai.
- TradingView ke performance tabs (Overview, Performance Summary, Trade List) ki madad se net profit, max drawdown, aur total trades ko analyze kiya ja sakta hai.

## Niyam
- [known/yes] Go long when 20-day EMA crosses above 50-day EMA, and close long / go short when 20-day EMA crosses below 50-day EMA | entry: Buy when 20 EMA is above 50 EMA | exit: Close position or reverse when opposite condition (20 EMA below 50 EMA) is met | stop: number nahi diya
