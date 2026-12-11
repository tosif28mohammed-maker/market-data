# Larry Connors Published This in 2008. It Still Prints Money.
स्रोत: transcript: Ali Casey | StatOasis · https://www.youtube.com/watch?v=MMwxlTZuxmg · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- Larry Connors ki 2008 me publish ki gayi 2-period RSI mean-reversion strategy ko S&P 500 ETF (SPY) aur ES Futures par 3,470 se zyada combinations me backtest kiya gaya.
- Original rules ke mutabiq S&P 500 index apne 200-day simple moving average (SMA) ke upar hona chahiye, aur 2-period RSI ke 5 se niche girne par close par long entry leni chahiye.
- Exit tab hota hai jab price ya close 5-day SMA ke upar cross kar jaye (original rule) ya phir testing me 20-bar exit, 14 ATR stop loss, aur 6 ATR profit target ko safety net ke roop me use kiya gaya.
- Backtest me 2 se 8 tak ke RSI lookbacks, alag-alag entry/exit thresholds, aur trending ya falling volatility filters ko test kiya gaya jisse yeh pata chala ki edge time ke sath decay nahi hua balki aur strong hua hai.
- Logical roop se yeh strategy isliye kaam karti hai kyunki S&P 500 ka long-term upward bias hai aur log short-term giravat (fear) par panic sell karte hain jisse market me bounce aane ka structural edge milta hai.

## Niyam
- [known/yes] Price 200 SMA ke upar ho, 2-period RSI < 5 ho toh close par long buy karein, aur jab close 5-day SMA ke upar cross kare tab exit karein | entry: S&P 500 index > 200-day SMA aur 2-period RSI < 5 hone par bar ke close par buy | exit: Close crosses above 5-day simple moving average (SMA) | stop: 14 ATR stop-loss (safety net ke roop me)
