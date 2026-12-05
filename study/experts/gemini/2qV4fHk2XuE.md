# NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling
स्रोत: transcript: Stock Sense · https://www.youtube.com/watch?v=2qV4fHk2XuE · Gemini ने पढ़ा 2026-12-05 17:22 UTC

## Point-by-point
- Stock Sense channel ne Nifty Spot par Opening Range Breakout (ORB) Option Selling strategy ko 8 saal ke historical options data (2019-2026) par backtest karke results share kiye hain.
- RAW Strategy Setup: 30-minute opening range (9:15 AM se 9:45 AM) ka High aur Low mark karo. 1-minute candle agar High ke upar close ho to Put short (sell) karo; agar Low ke neeche close ho to Call short karo. Strike: ATM. SL: Range ki opposite side. Exit: 15:29 PM. Is raw setup se 8 saal me ~21.6% CAGR return mila, par Max Drawdown 37% aur Sharpe ratio 0.84 tha.
- FINE-TUNED Strategy Setup (2 lakh parameter combinations test karne ke baad sabse best setup):
- 1. Opening Range: 45 minutes (9:15 AM se 10:00 AM) Nifty Spot candle ka High aur Low mark karo.
- 2. Buffer: 0.1% ka buffer add karo (High + 0.1% ke upar breakouts, Low - 0.1% ke neeche breakdowns).
- 3. Strike Selection: 1-strike In-The-Money (1-ITM) Option short (sell) karo (upside breakout par 1-ITM Put sell, downside breakdown par 1-ITM Call sell).
- 4. Stop Loss: 45-minute opening range ka Mid-Point (50% level).
- 5. Re-entries: Maximum 2 re-entries per day allow hain (agar SL hit hone ke baad market wapas us taraf move kare).
- 6. Exit: Intraday square-off at 15:29 PM (3:29 PM).
- 7. Capital & Margin: 1 lot (65 quantity) ke liye ~2 Lakh rupees margin (Expiry day par ~2.3 Lakh rupees). Backtest me 1 point slippage aur tamam taxes/brokerage deduct kiye gaye hain.
- Fine-tuned Strategy Results (8-Year Backtest): Total Net Profit ₹5.5 Lakhs (1 lot par), Annualized Return ~36%, Max Drawdown reduced to 22%, Sharpe Ratio 1.44, Calmar Ratio 1.66, Winning Days 56%, aur saare 8 ke 8 saal profitable rahe.
- VIX Filter Insights: India VIX < 12 hone par strategy loss/flat perform karti hai (low movement). VIX 12 se 20 ke beech me steady profit deti hai. VIX > 20 hone par maximum profit banta hai.
- DTE / Expiry Day Insight: 0 DTE (Expiry day) par strategy ka Win Rate sabse zyada (~64%) aur Total Profit Share ~39% rehne ke karan expiry day trade sabse lucrative hota hai. Strategy 0 se 5 DTE sabhi din kaam karti hai.
- Opening Range Size Filter: Jab 45-minute range 0.4% se chhoti hoti hai, tab breakout trading se highest profit (~53% win rate) hota hai. Jab range 0.8% se 1.0% badi hoti hai, tab profit kam ya loss hota hai.
- Backtesting Methodology & Edge Validation: Koi bhi strategy tabhi robust maani jati hai jab uske aaspas ke saare neighbor parameters (block of parameters) profitable hon. Sirf ek specific parameter par high return aana curve-fitting/luck ho sakta hai. Optimization hamesha 3-year in-sample training aur 1-year out-of-sample walk-forward testing ke sath honi chahiye.

## Niyam
- [new/yes] 45-minute Nifty Spot Opening Range Breakout (ORB) par 0.1% buffer aur 1-ITM option short (sell) strategy, SL at range mid-point, max 2 re-entries, exit at 15:29 PM. | entry: 9:15 se 10:00 AM (45 min) ka Nifty spot High aur Low mark karein. High par +0.1% aur Low par -0.1% ka buffer banayein. Agar 1-minute candle High + 0.1% ke upar close ho to 1-strike ITM Put sell karein. Agar Low - 0.1% ke neeche close ho to 1-strike ITM Call sell karein. Din me maximum 2 re-entries allowed hain. | exit: 15:29 PM par intraday position close karein. | stop: 45-minute range ka Mid-Point (50% Fibonacci/center level).
- [new/yes] Nifty Option Selling ORB strategy ko India VIX ke aadhar par filter karein: VIX < 12 ho to trading avoid karein; VIX 12-20 me normal position lein; VIX > 20 me maximum performance expect karein. | entry: Nifty ORB trade lene se pehle India VIX check karein. Agar India VIX 12 se kam ho to strategy me trade na lein. | exit: 15:29 PM | stop: 45-min range ka mid-point
- [new/yes] Nifty 45-minute ORB Option Selling strategy ko Expiry Day (0 DTE) par zaroor trade karein kyunki ye highest win rate (64%) aur 39% total profit share generate karti hai. | entry: Expiry day (Thursday/Current Expiry Day) par 45-min ORB setup banne par 1-ITM Call/Put sell karein. | exit: 15:29 PM | stop: 45-min range ka mid-point
- [new/yes] Filter Nifty 45-min ORB trades by opening range percentage: Range width < 0.4% wale din breakout trades ki profitability 53% hoti hai; Range width 0.8%-1.0% wale din trade avoid karein. | entry: Opening range width percentage nikalein = (45-min High - 45-min Low) / 45-min Low * 100. Agar range % < 0.4% ho to breakout trade lein. Agar range % 0.8% se 1.0% ke beech ho to trade avoid ya reduce karein. | exit: 15:29 PM | stop: 45-min range ka mid-point
- [new/no] Strategy Fine-Tuning Rule: Kisi bhi raw strategy ko tabhi fine-tune/optimize karein jab uska unoptimized base version multi-year data par overall positive returns (net profit) de raha ho. | entry: Pehle base/raw strategy test karein. Agar overall expectancy positive hai, tabhi parameters optimize karein. Loss-making raw strategy ko fine-tune karke profit me lane ki koshish over-fitting / luck factor hoti hai. | exit: N/A | stop: N/A
- [new/no] Walk-Forward Backtesting Framework: Strategy parameters ko 3 saal ke historical data (In-Sample) par train karein aur agle 1 saal ke unseen data (Out-of-Sample) par test karke edge confirm karein. | entry: N/A | exit: N/A | stop: N/A
