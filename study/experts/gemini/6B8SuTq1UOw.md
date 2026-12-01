# Shubham Agrawal's 23 EMA + Supertrend Swing Trading Strategy
स्रोत: transcript: Strategy in minutes · https://www.youtube.com/watch?v=6B8SuTq1UOw · Gemini ने पढ़ा 2026-12-01 08:38 UTC

## Point-by-point
- Strategy ko Mid-cap aur Small-cap stocks par daily timeframe par use kiya jata hai (Large-caps avoid karein kyunki unme bade momentum moves kam milte hain).
- Indikators: Default Supertrend (10, 3) aur 23 Exponential Moving Average (23 EMA).
- Entry condition: Supertrend Red (bearish) se Green (bullish) hona chahiye aur kam se kam 5 consecutive daily candles tak Supertrend line BILKUL FLAT honi chahiye (koi slope nahi).
- Jab 5-day flat Supertrend phase ke dauraan bane swing high ke UPAR koi Daily candle close ho jaye, tab buy entry lein.
- Working professionals ke liye option: Breakout entry ke liye Daily close ka wait karne ke bajaye 1-Hour candle close above swing high ko bhi entry trigger maana ja sakta hai.
- Missed Breakout Rule: Agar breakout candle bahut badi ho aur entry miss ho jaye, to breakout price level ke 2% se 3% dip/pullback aane par entry lein.
- V-Shape Recovery Exclusion Filter: Agar stock me V-shape recovery ho aur Supertrend bina 5-day flat base banaye seedhe rally kar jaye, to late high level consolidation ko buy mat karein. Trade sirf bottom consolidation breakout par lein.
- Targets: Fixed target Option - Target 1 = +10%, Target 2 = +20%.
- Stop-Loss: Consolidation phase (flat Supertrend swing) ka low initial stop-loss hota hai.
- Trailing Exit: Target-based trading ke bajaye daily candle 23 EMA ke neeche close hote hi pure position se exit kar jayein.

## Niyam
- [new/yes] Mid/Small-Cap 23 EMA + 5-Day Flat Supertrend Swing Base Breakout Strategy: Buy on daily candle close above 5-day flat Supertrend high after Red-to-Green flip; SL at range low, Exit at +10%/+20% or daily close below 23 EMA. | entry: Supertrend (default 10,3) Red se Green hone ke baad kam se kam 5 consecutive daily candles tak flat hona chahiye. Consolidated range ke swing high ke upar Daily candle (ya 1-Hour candle) close hone par buy entry lein. Breakout miss hone par breakout level ke 2% - 3% dip range me re-entry lein. | exit: Fixed Target 1: +10%, Target 2: +20%; YA trailing exit jab daily candle 23 EMA ke neeche close ho jaye. | stop: Consolidation base / flat Supertrend range ka swing low.
- [new/yes] Strategy Validation Testing Sizing Rule: Nayi trading strategy ko real market me test karte waqt initial 6 mahine tak normal capacity ka sirf 10% (1/10th) quantity trade karein. | entry: Naye trading setup ke execution pehle 6 mahine ke live testing window me actual planned lot size / capital ka max 10% allocate karein. | exit: Strategy execution test period finish hone par. | stop: Per-trade risk logic as defined by core strategy.
