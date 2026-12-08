# VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading
स्रोत: transcript: Himanshu Arora · https://www.youtube.com/watch?v=AO0RVAuXfEE · Gemini ने पढ़ा 2026-12-08 20:41 UTC

## Point-by-point
- Strategy Type: 5-minute Heikin Ashi chart par VWAP support/resistance ke sath MACD crossover confirmation par intraday entry.
- Instruments: High liquidity instruments jaise Nifty, Bank Nifty, liquid stocks (e.g. Divis Lab, Bosch), crude oil, natural gas.
- Chart Setup: 5-minute timeframe, Heikin Ashi candles (body-only preferred, wicks remove ki ja sakti hain), intraday standard VWAP aur MACD indicator.
- Short Entry Setup: Price VWAP ke paas jakar resistance face kare (VWAP se reject hokar niche aaye/lower high banaye) aur MACD bearish sell crossover generate kare. MACD sell signal wali candle ke low ke niche short sell karein.
- Long Entry Setup: Price VWAP ke paas aakar support le aur MACD bullish buy crossover generate kare. Wahan long position banayein.
- Exit / Stop-Loss Mechanism: Agar trade opposite jaye, to MACD ka reverse crossover aate hi position se exit karein (cost-to-cost ya chote loss me exit). Target ke liye trailing ya din ke aakhri ghante (EOD) me profit book karein.
- Filter: Liquidity filter - illiquid stocks ya products me ye setup use na karein kyunki VWAP bina volume/liquidity ke kaam nahi karta.

## Niyam
- [new/yes] 5-minute Heikin Ashi chart par jab price VWAP se rejection/resistance le aur MACD bearish cross (sell signal) de, to candle low break par Short karein; exit opposite MACD buy signal ya EOD par karein. | entry: Jab price VWAP ke niche reject ho aur MACD sell crossover de, to signal candle ke low ke niche short sell | exit: Opposite MACD buy signal aane par cost/chote profit-loss me exit ya din ke ant (EOD) me square-off | stop: Opposite MACD crossover ya VWAP ke upar candle close (exact numerical stop loss video me nahi diya)
- [new/yes] 5-minute Heikin Ashi chart par jab price VWAP par support banaye aur MACD bullish cross (buy signal) de, to Long buy karein; exit opposite MACD sell signal ya EOD par karein. | entry: VWAP par support confirm hone ke baad jaise hi MACD buy crossover de, long position enter karein | exit: MACD sell signal trigger hone par ya intraday session ke end me | stop: Opposite MACD crossover ya VWAP ke niche breakdown (exact numerical stop loss video me nahi diya)
