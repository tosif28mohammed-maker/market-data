# Larry Connors 2-Period RSI Mean Reversion Strategy
स्रोत: transcript: Estrategias Ganadoras de Trading · https://www.youtube.com/watch?v=grsvn0YgShs · Gemini ने पढ़ा 2026-12-24 02:58 UTC

## Point-by-point
- Larry Connors ki 2-period RSI mean reversion strategy ka backtest 18 saal (2009 se abhi tak) ke data par kiya gaya hai.
- Strategy ka mool siddhant yeh hai ki market jab apne trend me hote hue bhi temporary extreme oversold zone me chala jaye, tab mean reversion trade li jaye.
- Trend filter ke roop me price ka 200-period Simple Moving Average (SMA) ke upar hona zaroori hai taaki uptrend confirm ho sake.
- Oversold filter ke roop me 2-period RSI (Relative Strength Index) ka value 10 ke neeche hona chahiye.
- Entry condition: Jab price 200 SMA ke upar ho aur 2-period RSI 10 ke neeche ho, tab candle ke close par long / buy position leni chahiye.
- Exit condition: Position tab tak hold ki jayegi jab tak price 5-period Simple Moving Average ke upar close na de de.
- Video me Russell 2000 ETFs aur futures par 30-minute timeframe par iska backtest dikhaya gaya hai, jisme 65% win rate aur 0.76 Sharpe ratio mila hai.
- Time filter: Is strategy ko behtar performance ke liye sirf subah 10:00 AM se raat 10:00 PM ke beech execute karne ka restriction lagaya gaya hai.

## Niyam
- [known/yes] 200 SMA ke upar uptrend me 2-period RSI < 10 hone par buy karein, aur 5-period SMA ke upar close aane par exit karein | entry: Candle close par buy jab price 200 SMA ke upar ho aur 2-period RSI < 10 ho | exit: Jab price 5-period Simple Moving Average ke upar close de de | stop: number nahi diya
