# I Backtested Every SPY Mean-Reversion Strategy. Here's What Survived.
स्रोत: transcript: Algovibes · https://www.youtube.com/watch?v=7G8HOUttqIw · Gemini ने पढ़ा 2026-12-24 23:09 UTC

## Point-by-point
- SPY par 4,360 mean reversion strategies ka backtest kiya gaya jisme daily, 2-day, 3-day, 5-day, aur weekly bars shamil the.
- Strategies mein 10 common mean reversion families jaise price/return Z-score, Bollinger style rules, RSI, Williams R, internal bar strength, drawdown, streaks, gaps, aur moving average distance ko test kiya gaya.
- Har entry aur exit par घोषित (declared) fees aur slippage shamil kiya gaya, aur short positions ke liye borrowing cost bhi jodi gayi.
- Walk-forward optimization process ka use kiya gaya jisme training window aur validation window ko alag rakha gaya, sath hi 30-bar purge aur 5-bar embargo ka upyog kiya gaya.
- Sabse majboot candidate ek Daily Long-Only Close Price Z-score strategy payi gayi jisme 5-bar lookback aur 1 standard deviation entry threshold ka use kiya gaya.
- Is daily 5-bar close Z-score strategy ka median pre-holdout walk-forward Sharpe ~0.70 tha aur final 20% evaluation period mein net Sharpe ~0.97, annual compounded return ~13%, aur total return ~127% raha.

## Niyam
- [known/yes] Daily Long-Only Close Price Z-Score Strategy on SPY with 5-bar lookback and 1 standard deviation entry threshold | entry: Enter long when close price Z-score crosses below -1 standard deviation using a 5-bar lookback | exit: Exit position based on mean reversion model specifications (transcript galat ho sakti hai) | stop: number nahi diya
