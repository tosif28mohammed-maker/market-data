# How Grid Strategy Works in Nifty | Full Breakdown
स्रोत: transcript: joshiQuant · https://www.youtube.com/watch?v=_OaFrOSR8ZI · Gemini ने पढ़ा 2026-12-19 21:33 UTC

## Point-by-point
- Grid trading strategy ka use Nifty 50 par daily timeframe par backtest ke sath kiya gaya hai jisme 500 points ka fixed grid interval set kiya gaya hai.
- Directional grid strategy ke antargat jab market upar ya neeche 500 points move karti hai, toh candle closing par entry li jaati hai aur uske baad exact 500 points par stop-loss aur target set hota hai.
- Agar price base line se 500 points upar close ho, toh buy trade initiate hota hai aur 500 points neeche stop-loss aur 500 points upar target lagta hai.
- Agar price base line se 500 points neeche close ho, toh sell trade initiate hota hai aur 500 points upar stop-loss aur 500 points neeche target lagta hai.
- Martingal strategy ka option bhi grid me use kiya ja sakta hai (jisme loss ke baad next trade ki quantity double ki jati hai), lekin isme bada risk hone ki wajah se ise shuruat me avoid karne ki salah di gayi hai.
- Options selling me grid strategy kaafi accha kaam karti hai kyunki options naturally mean-reverting asset hote hain aur maximum options zero par expire hote hain.

## Niyam
- [new/yes] Nifty par 500 points ke fixed grid interval aur daily timeframe par directional grid strategy use karein: jab price base line se 500 points upar close ho tab buy initiate karein aur agar 500 points neeche close ho toh sell initiate karein, jisme entry ke baad exact 500 points par stop-loss aur 500 points par target lagaya jata hai. | entry: Candle close hone par jab price base line se +500 points (Buy) ya -500 points (Sell) ho | exit: Exact 500 points target hit hone par ya bada gap up/gap down hone par | stop: Exact 500 points entry point se opposite direction me
