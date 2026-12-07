# Rolling ATM Straddle Strategy | Sell a Straddle Every Hour with a 25% Stop Loss
स्रोत: transcript: Lemonn · https://www.youtube.com/watch?v=1AIdudZfzmI · Gemini ने पढ़ा 2026-12-07 22:01 UTC

## Point-by-point
- Nifty mein Monday, Tuesday aur Friday ko har 1 ghante par ATM Straddle sell karne ki strategy follow ki jaati hai.
- 09:16 AM par sabse pehle margin benefit ke liye OTM (Rs 20 range) Call aur Put hedges buy kar liye jaate hain.
- Nifty mein total 6 time slots mein ATM Call + ATM Put (Straddle) sell kiya jaata hai: (1) 09:16-10:16, (2) 10:17-11:16, (3) 11:17-12:16, (4) 12:17-13:16, (5) 13:17-14:16, (6) 14:17-15:28.
- Har individual option leg par 25% ka strict stop loss lagaya jaata hai.
- Har slot ke khatam hone par forcibly position exit kar di jaati hai taaki earned profit lock ho sake.
- Sensex mein Wednesday aur Thursday ko trading hoti hai. Morning volatility se bachne ke liye 09:16 AM par Rs 20 waale Call aur Put buy kiye jaate hain.
- Sensex mein pehla slot 09:16/09:17 AM se 10:30 AM tak OTM-2 Strangle sell hota hai, jisme 50% stop loss lagta hai.
- Sensex ke baaki slots mein ATM Straddle sell hota hai: (1) 10:35-12:30, (2) 12:35-13:30, (3) 13:35-15:28, har ek leg par 50% stop loss ke saath.
- Sensex mein profit trailing rule: Har 2,000 rupee profit per lot par 1,000 rupee profit lock/trail kiya jaata hai (jaise 4,000 profit par 2,000 lock, 6,000 profit par 3,000 lock).
- High-frequency multi-slot trading strategy hone ke kaaran isko manual karne ke bajaye Algo platform (AlgoTest, StockMock, Tradetron) par chalana zaroori hai.
- Yeh strategy bade capital (jaise 1 Crore) ke liye hai; 1-2 lot se karne par fixed per-order brokerage charges saara profit kha jaate hain.

## Niyam
- [new/yes] Nifty Hourly Rolling ATM Straddle Strategy: Sell ATM Call + Put every hour with 25% individual leg SL on Mon/Tue/Fri and exit at hour end. | entry: 09:16 AM par OTM hedges buy karein. Phir 09:16, 10:17, 11:17, 12:17, 13:17, 14:17 IST par ATM Call aur Put sell karein. | exit: Har slot ke end par (10:16, 11:16, 12:16, 13:16, 14:16, 15:28 IST) time exit karein ya 25% SL hit hone par leg exit karein. | stop: Har individual option leg par 25% stop-loss.
- [new/yes] Sensex Multi-Slot Options Strategy: Sell OTM-2 Strangle first, then ATM Straddles with 50% leg SL and step-wise profit trailing on Wed/Thu. | entry: 09:16 AM par Rs 20 Call aur Put hedges buy karein. 09:16/09:17 AM par OTM-2 Strangle sell karein. 10:35 AM, 12:35 PM, 13:35 PM par ATM Straddles sell karein. | exit: Slots ke end time (10:30, 12:30, 13:30, 15:28 IST) par time exit karein ya 50% SL / profit trailing stop hit hone par exit karein. | stop: Har individual leg par 50% stop-loss. Trailing SL: Har Rs 2,000 profit per lot badhne par Rs 1,000 profit lock karein.
- [new/no] High-frequency multi-slot intraday option selling strategies require large capital/lot sizes and algorithmic execution to prevent fixed brokerage charges from turning net returns negative. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
