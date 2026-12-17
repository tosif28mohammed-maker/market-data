# Optimized RSI Kernel with KDE and Supply-Demand Zones Strategy
स्रोत: transcript: AlgoTrade Pro · https://www.youtube.com/watch?v=hsxseP-yo_0 · Gemini ने पढ़ा 2026-12-17 22:21 UTC

## Point-by-point
- Classic RSI oversold/overbought signals (buy below 30, sell above 70) generate too many false signals and lead to drawdowns exceeding 80% when traded blindly.
- Using Flux Charts' Optimized RSI Kernel based on Kernel Density Estimation (KDE) scores each reversal signal based on historical similarities.
- Filtering RSI signals to take only those with a KDE value greater than 50% improves win rate to ~55%, turns net profit positive (~100% across tested assets), and drops maximum drawdown to ~11%.
- Combining high KDE RSI signals with multi-timeframe supply and demand zones further enhances performance by taking long entries only inside demand zones and short entries only inside supply zones.

## Niyam
- [new/yes] Go long when RSI shows a bullish oversold signal with Kernel Density Estimation (KDE) score > 50%, and go short when RSI shows a bearish overbought signal with KDE score > 50% | entry: Enter long/short when optimized RSI kernel indicates a reversal signal with KDE score > 50% | exit: Trailing stop loss | stop: ATR-based stop loss
- [new/yes] Go long when price pulls back into a demand zone and prints a bullish RSI signal with high KDE value, or go short when price enters a supply zone and prints a bearish RSI signal with high KDE value | entry: Enter long inside a demand zone upon a high-KDE bullish RSI signal; enter short inside a supply zone upon a high-KDE bearish RSI signal | exit: Next major key level / resistance zone for longs, support level for shorts | stop: Just below the demand zone for longs, just above the supply zone for shorts
