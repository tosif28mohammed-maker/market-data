# NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling
स्रोत: transcript: Stock Sense [groq] · https://www.youtube.com/watch?v=2qV4fHk2XuE · Gemini ने पढ़ा 2026-12-05 18:10 UTC

## Point-by-point
- Video explains a pure NIFTY Opening Range Breakout (ORB) option‑selling strategy using the first 30 minutes (9:15‑9:45 IST) high‑low as the range
- Entry is triggered on a 1‑minute candle that closes above the high → short a call (ATM) or below the low → short a put (ATM)
- Only one trade per day is taken – the first 1‑min candle that breaches the range determines the position
- Exit is at the end of the same trading day (or at same‑day expiry of the option) – position is closed regardless of profit
- Stop‑loss is not a fixed point; it is the opposite side of the opening range (high for a short put, low for a short call)
- Position size is fixed at 1 NIFTY lot = 65 contracts; required margin ≈ ₹2 lakh per naked lot
- Back‑test uses 8 years of data (2019‑2026) and reports average annual return ≈ 21 % (Sharpe 0.84, Calmar 0.57, max DD 37 %)
- Assumed slippage = 1 point (≈ ₹1 premium) based on live‑order fill analysis
- No additional filters (volume, delivery, VIX, etc.) are applied – the strategy is purely price‑action based
- Logical insight: a strategy should be evaluated over multiple years (≥ 3‑4 yr) to assess drawdown, Sharpe and Calmar before live deployment

## Niyam
- [known/yes] Use 30‑minute opening range (9:15‑9:45 IST) high‑low of NIFTY spot as breakout zone | entry: If 1‑min close > range high → short ATM call; if 1‑min close < range low → short ATM put | exit: Close position at market close (same day) | stop: SL = opposite side of range (high for short put, low for short call)
- [known/yes] Take at most one trade per day – the first 1‑min candle that breaches the opening range determines the trade | entry: first qualifying 1‑min candle after 9:45 IST | exit: end‑of‑day closure | stop: 
- [known/yes] Position size = 1 NIFTY lot (65 contracts); required margin ≈ ₹2 lakh per naked lot | entry:  | exit:  | stop: 
- [known/yes] Assume slippage of 1 point (≈ ₹1 premium) per trade, based on live‑order fill analysis | entry:  | exit:  | stop: 
- [known/yes] No additional filters (volume, delivery, VIX, FII) – strategy relies solely on price action of NIFTY spot | entry:  | exit:  | stop: 
- [new/no] Logical: Validate any strategy over ≥ 3 years of back‑test data to assess drawdown, Sharpe and Calmar before live trading | entry:  | exit:  | stop: 
