# 20 Years of Backtesting the RSI Trading Strategy
स्रोत: transcript: Chantelle - Lach Quant · https://www.youtube.com/watch?v=jTbj-InTvRw · Gemini ने पढ़ा 2026-12-12 01:44 UTC

## Point-by-point
- RSI standard 14-period (implied by classic RSI) daily closing values ko use karein.
- Long entry rule: Jab daily RSI close 30 ya usse kam ho, toh agle din market open par long position enter karein.
- Long exit rule: Jab daily RSI wapas badhkar 50 tak pahunch jaye ya cross kar jaye, toh agle din open par exit karein.
- Short entry rule: Jab daily RSI close 70 ya usse zyada ho, toh agle din market open par short position enter karein.
- Short exit rule: Jab daily RSI wapas girkar 50 tak pahunch jaye, toh agle din open par exit karein.
- Backtest scope: Is strategy ko 28 Forex currency pairs par 2005 se 2025 tak ke daily historical data par test kiya gaya hai.

## Niyam
- [known/yes] RSI standard 30/50 mean reversion strategy on daily timeframe | entry: Next day open when daily RSI closes at or below 30 for long, or at or above 70 for short | exit: Next day open when daily RSI returns back to 50 | stop: number nahi diya
