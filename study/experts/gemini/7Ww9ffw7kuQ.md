# Backtest 100+ TRADING Strategy for FREE | How to Backtest A Trading Strategy
स्रोत: transcript: Neeraj joshi · https://www.youtube.com/watch?v=7Ww9ffw7kuQ · Gemini ने पढ़ा 2026-12-01 08:38 UTC

## Point-by-point
- Video mein Streak platform ka use karke 100+ pre-made trading strategies aur custom strategy create & backtest karne ka poora tarika dikhaya gaya hai.
- Strategy 1 (Pre-made Daily Positional): 1-Day candle timeframe par 5 saal ke historical data (8 Sept 2019 - 12 Aug 2024) par 15% Stop Loss aur 25% Target ke saath test karne par cumulative profit 61% raha (kuch individual stocks mein 128% se 169% tak profit hua).
- Timeframe Decay Insight: Usi pre-made strategy ko jab 5-minute intraday timeframe par (5% SL, 10% Target) apply kiya gaya, to gross return sirf +0.41% raha aur 5000+ total trades hone ke karan brokerage & statutory charges milakar net heavy loss nikal kar aaya.
- Custom Strategy Setup (5-Min Intraday): Tata Motors & Nifty 50 universe par 5-minute timeframe mein 50 EMA > 100 EMA cross-above aur 50 VWAP > 50 EMA cross-above par Buy entry, 2% Stop Loss, 4% Target aur 50 EMA < 100 EMA / VWAP cross-below par Exit rules set karke backtest kiya gaya.
- Backtest Validation Principle: Kisi bhi strategy ko live market mein paisa lagane se pehle 5-year historical data par transaction charges include karke test karna zaroori hai.

## Niyam
- [new/yes] 50 EMA & 100 EMA with 50-Period VWAP Dual Cross-Above Intraday Strategy: 5-minute chart par jab 50-period EMA 100-period EMA ko upar ki taraf cross kare (50 EMA crosses above 100 EMA) AUR 50-period VWAP 50-period EMA ko upar cross kare, tab Buy entry lein; Stop-Loss 2%, Target 4% rakhein ya jab 50 EMA 100 EMA ke neeche / 50 VWAP 50 EMA ke neeche cross kare tab Exit karein. | entry: 5-min chart par 50-period EMA crosses above 100-period EMA AND 50-period VWAP crosses above 50-period EMA | exit: Target 4% hit hone par ya 5-min 50 EMA crosses below 100 EMA / 50 VWAP crosses below 50 EMA | stop: 2% initial price stop-loss
- [new/yes] Strategy Timeframe Compression & Transaction Cost Impact Rule: Multi-year daily timeframe par 60%+ positive return dene wali breakout/trend strategy ko jab 5-minute intraday me convert karte hain, to high trade frequency (>5000 trades) ki wajah se brokerage/slippage fees net profitability ko wipe out karke portfolio loss me daal deti hain; isliye timeframe change ke saath transaction friction backtest karna zaroori hai. | entry: N/A | exit: N/A | stop: N/A
