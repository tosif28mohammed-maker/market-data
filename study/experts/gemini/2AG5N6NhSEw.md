# This Swing Trading Strategy was Backtested on 2000 Stocks — Here’s What Happened
स्रोत: transcript: Investing with Harsh & Apoorva · https://www.youtube.com/watch?v=2AG5N6NhSEw · Gemini ने पढ़ा 2026-11-30 21:34 UTC

## Point-by-point
- Impulse Pullback Swing Trading Strategy: 5.5 saal ke daily chart data par Market Cap > Rs 500 crore ke 1,958 stocks par backtest ki gayi strategy.
- Impulse Move Filter: 1 se 4 daily candles ke andar pehli candle ke Low se aakhri candle ke Close tak 10% ya usse zyaada ki tezi (move >= 10%) honi chahiye.
- Clean Candle Filter: Impulse move ki sabhi 1-4 candles 'clean/green' honi chahiye (sellers ka pressure nahi hona chahiye). Video me iske liye unka proprietary 'Novawith Indicator 3' use kiya gaya hai.
- Limit Entry Rule: Impulse move ke top par buy mat karo. Pehli candle ke Low se 3% upar Buy Limit Order lagakar rakho aur price pullback ka wait karo.
- Stop-Loss Rule: Pehli candle ke Low se 0.5% neeche Stop Loss rakho (Entry price se kul risk taqreeban 3.5% ka rehta hai).
- Target Rule: Impulse move ki aakhri candle ka High price hi Target hoga (Risk-to-Reward ratio lagbhag 1:3 rehta hai).
- Timeout Rule: Agar 30-45 din ke andar limit order fill nahi hota ya fill hone se pehle hi price stop-loss level tod deta hai, to order cancel kar do.
- Position Sizing & Capital Allocation: Portfolio ko max 30 slots/positions me baanto (har trade me max 1/30th ya 3.33% capital deployment). Agar 30 slots full hain to naye signals skip karo.
- Market Regime Filter: Yeh momentum system sirf confirmed Bull Market / strong upward market momentum aur acchi market breadth me sabse behtar kaam karta hai; sideways ya bearish market me ise use mat karo.
- Backtest Performance Stats: Win rate 32.7% (low accuracy), Avg Winner +10.8%, Avg Loser -3.81% (gap downs included), 5.5 saal me CAGR 57.3% vs Nifty Smallcap 100 CAGR 18.9%, Max Drawdown -24.7% vs Smallcap Index -33.4%.

## Niyam
- [new/yes] Impulse Pullback Swing Strategy: Market Cap > 500 Cr stocks me jab 1-4 daily candles me 10%+ ki tezi bane aur sabhi candles clean (green) hon, tab pehli candle ke low se 3% upar Buy Limit lagayein, SL pehli candle ke low se 0.5% neeche aur Target impulse candle ka High rakhein. | entry: Pehli impulse candle ke Low price se 3% upar Limit Buy Order lagayein aur price ke pullback hone ka wait karein. | exit: Impulse move ki aakhri candle ka High price touch hote hi full target book karein. | stop: Pehli impulse candle ke Low price se 0.5% neeche (Entry se approx 3.5% risk).
- [new/yes] Impulse Pullback Position Sizing Rule: Trading capital ko max 30 equal slots (har position me max 3.33% capital) me split karein; agar sabhi 30 slots full hon to naye buy signals skip karein. | entry: Jab slots khali hon aur valid setup bane tab 1/30th portfolio value deploy karein. | exit: Target ya Stop loss hit hone par slot khali karein. | stop: N/A
- [new/partly] Bull Market Momentum Regime Filter: Impulse pullback swing system ko sirf tabhi active rakhein jab broad market (Nifty / Smallcap index) confirmed uptrend/bull phase aur strong market breadth me ho; sideways ya bear market me is system ko paused rakhein. | entry: Broad market index uptrend / bull phase me hone par hi impulse pullback trades execute karein. | exit: Market regime sideways ya bearish hone par naye momentum trades lene se bachein. | stop: N/A
