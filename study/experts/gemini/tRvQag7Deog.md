# 1% Weekly Target Options Strategy Backtest
स्रोत: transcript: Trading Chanakya · https://www.youtube.com/watch?v=tRvQag7Deog · Gemini ने पढ़ा 2026-12-24 23:09 UTC

## Point-by-point
- Kundan Prajapati ki weekly options strategy ka backtest kiya gaya hai jisme Nifty 50 par har Monday subah 9:45 AM par trade banaya jata hai.
- Expiry selection: Current week ke bajaye next week ki expiry select karni hoti hai (jaise next Tuesday expiry).
- Spread structure (Spot se 200 points door): 200 points door 1 Call Buy, uske baad agle 200 points door 3 Calls Sell, aur fir agle 200 points door 2 Calls Buy ki jati hain (Ratio Spread).
- Capital requirement: Option selling aur margin ke liye kam se kam ₹1 lakh se ₹1,10,000 tak ki capital honi chahiye.
- Net premium condition: Net credit ya debit 0.5% (aadhe percent) se zyada nahi hona chahiye. Agar debit ya credit zyada aaye toh strike prices ko 400 points door shift kar dena chahiye.
- Target and Stop Loss: Strategy ka weekly target 1% ya max 1% ka stop loss hai, jo pehle aa jaye use le lena chahiye.
- Exit rule: Har haal me Friday tak position se exit kar dena chahiye chahe profit ho ya loss, taaki akhir ke 2 dino me gamma ka negative impact na pade.
- Backtest results (5-6 mahine): 23 total trades me se 17 profitable rahe (approx 65-70% accuracy), average profit ₹8,000 aur average loss ₹14,500 ke aas-paas raha.
- Risk/Drawdown: Bade gap-up ya market events ke dauran 5% se 7% tak ka bada loss ho sakta hai jise recover karne me kai mahine lag sakte hain.

## Niyam
- [new/yes] Har Monday subah 9:45 AM par Nifty me next week ki expiry select karke 200 points door 1 CE buy, 400 points door 3 CE sell aur 600 points door 2 CE buy karein | entry: Monday 9:45 AM | exit: Friday ko ya 1% target/stop loss hit hone par | stop: Invested capital ka 1%
