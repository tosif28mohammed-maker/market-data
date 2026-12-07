# ₹10K BTST Bank Nifty Option Buying Strategy – Part 2 | Real Results & Trade Analysis
स्रोत: transcript: Sanket Thakar, CMT · https://www.youtube.com/watch?v=8rgJ9-4vfyo · Gemini ने पढ़ा 2026-12-07 22:48 UTC

## Point-by-point
- Strategy ka mukhya uddeshya Bank Nifty me overnight gaps aur subah ke gamma explosions ka fayda uthana hai.
- Har trading day subah 9:20 AM par Bank Nifty option chain se Call aur Put dono taraf aisi strike chunni hai jiska LTP ₹100 ke sabse kareeb ho (chahe OTM kitna bhi door ho).
- Entry ke liye 9:20 AM ke LTP se 50% upar Buy Stop order lagana hai (jaise ₹100 ka option ho to ₹150 par entry trigger).
- Stop-loss entry price se theek 50% neeche rakha jata hai (jaise ₹150 entry par ₹75 SL). Agar intraday me SL hit ho to turant exit.
- Intraday me koi target nahi hota; position ko overnight hold karke agle trading din subah 9:25 AM par market price par square off kiya jata hai (BTST).
- Backtest me weekly ke bajaye Bank Nifty monthly options use kiye gaye hain. Strategy ki win rate lagbhag 46% aati hai par asymmetric upside ke chalte long-term profitable rehti hai.
- Capital requirement: 1 lot ke liye margin ~₹6,000 lagta hai, par max drawdown (~₹31,000) jhelne ke liye per lot kam se kam ₹50,000 ka total capital buffer rakhna zaroori hai.

## Niyam
- [new/yes] Bank Nifty BTST Gamma Option Buying: Har din 9:20 AM par Call aur Put dono me ₹100 ke sabse kareeb LTP wali monthly strike chuno; LTP se 50% upar Buy Stop lagao; entry hone par 50% SL lagao aur agle din 9:25 AM par position exit karo. | entry: Subah 9:20 AM par 1 CE aur 1 PE chun kar jinka premium ₹100 ke sabse paas ho, dono par 9:20 AM LTP + 50% par Buy Stop order lagao (e.g. ₹100 ka LTP ho toh ₹150 par entry). Agar din me dono trigger hon to dono me enter karo. | exit: Agle trading day subah 9:25 AM par open position ko square off karo; koi fixed profit target intraday me nahi rakhna hai. | stop: Entry price se 50% neeche (e.g. ₹150 par entry to ₹75 SL); intraday me hit ho jaye to exit.
- [new/yes] Option Buying Capital Allocation Buffer Rule: Low margin option buying setups me sirf per-lot margin (₹6,000) dekh kar trade na karein, historical max drawdown (~₹31,000) ka buffer jod kar kam se kam ₹50,000 capital per lot allocate karein. | entry: Position sizing karte waqt | exit: number nahi diya | stop: number nahi diya
