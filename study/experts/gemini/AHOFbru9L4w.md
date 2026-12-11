# RSI 2 Strategy Backtested on the S&P 500: 70% Win Rate
स्रोत: transcript: Forex Take Profit · https://www.youtube.com/watch?v=AHOFbru9L4w · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- S&P 500 (SPY fund data) par 2-period RSI ki classic mean reversion strategy ka backtest (Jan 2000 se Nov 2026 tak).
- Trend filter: Daily close 200-day Simple Moving Average (SMA) ke upar hona chahiye.
- Entry condition: Jab 2-day RSI < 10 par close ho, toh agle din ke open par buy karein.
- Exit condition: Jab daily close 5-day SMA ke upar ho jaye, toh agle din ke open par sell karein.
- Stop-loss: Classic rules me koi stop-loss nahi hota.
- Position sizing aur costs: 1 trade at a time, poora account ek trade me, koi leverage nahi, aur dono taraf 0.05% cost (spread aur slippage).
- Backtest results: 204 trades me 70.1% win rate, profit factor 1.83, max drawdown 15%.
- Cost sensitivity: 0.05% cost par +96.1% return, jabki 0.1% cost par return girkar +59.9% reh jata hai.

## Niyam
- [known/yes] 200 SMA ke upar trend filter lagakar aur 2-day RSI < 10 par agle din open mein buy karein, exit 5-day SMA ke upar close hone par agle din open mein karein | entry: Agle din ka open, jab pichle din close par 2-day RSI < 10 ho aur price 200-day SMA ke upar ho | exit: Agle din ka open, jab daily close 5-day Simple Moving Average (SMA) ke upar ho jaye | stop: Number nahi diya (classic rules me stop-loss nahi hota)
