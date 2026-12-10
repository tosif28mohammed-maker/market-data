# Mahesh Kaushik Swing Trading Strategy Backtest
स्रोत: transcript: Quant Yogi · https://www.youtube.com/watch?v=BnBz9qsfVZw · Gemini ने पढ़ा 2026-12-10 08:53 UTC

## Point-by-point
- Mahesh Kaushik Swing Trading Strategy (SST Strategy) ka backtest 7 saal ke data par Nifty 100 stocks par kiya gaya hai.
- System Daily timeframe par kaam karta hai aur yeh long-only portfolio system hai jisme 10 lakh initial capital aur maximum 50 transactions ki limit rakhi gayi hai.
- Indicators me 20-day high aur 20-day low (rolling basis par) ka upyog hota hai, jisme blue line 20-day high aur red line 20-day low ko darshati hai.
- Case 0 (Original Strategy): Stock 20-day low (red line) ko touch karne ke baad jab wapas 20-day high (blue line) ko touch karta hai tab buy entry ki jati hai, target 6% rakha gaya hai bina kisi stop-loss ke.
- Case 1 (Improved Strategy): Maximum averaging 3 tak allow ki gayi hai, profit target 15% rakha gaya hai, aur doosri entry ke liye minimum gap 10% price drop ka hona chahiye.
- Case 2 (Stop-loss Variant): Case 1 ke parameters ke sath maximum holding period 365 days rakha gaya hai; agar 365 din me target hit na ho toh stock ko exit kar diya jata hai.

## Niyam
- [known/yes] Nifty 100 stocks me 20-day low ko touch karne ke baad jab stock 20-day high ko touch kare tab entry karein | entry: Jab stock pehle 20-day low ko touch kare aur fir wapas 20-day high ko cross/touch kare | exit: 6% fixed target hit hone par | stop: number nahi diya
- [new/yes] Mahesh Kaushik Strategy FIFO vs LIFO aur 15% target ke sath averaging setup | entry: Pehli entry ke baad agar stock additional 10% ya usse zyada neeche girakar 20-day low fir touch kare aur 20-day high par wapas aaye toh max 3 times tak averaging/multiple entries karein | exit: Individual ya average price par 15% target achieve hone par | stop: number nahi diya
- [new/yes] Time-based exit stop-loss rule for swing trading | entry: 20-day high/low breakout setup par entry | exit: Agar trade 365 din tak target hit na kare toh position se exit kar dein | stop: 365 days holding time limit
