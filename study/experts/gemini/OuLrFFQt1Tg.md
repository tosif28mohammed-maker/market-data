# Option Selling में Strike Selection का सही तरीका
स्रोत: transcript: Sanjay Kathuria Learning  · https://www.youtube.com/watch?v=OuLrFFQt1Tg · Gemini ने पढ़ा 2026-12-29 04:30 UTC

## Point-by-point
- Short Strangle execute karne ke liye index ya stock me current market price se thoda dur ka Call (CE) aur Put (PE) becha jata hai.
- Option trading tool ke Quant ya Fast Create mode ka use karke manual strike selection ki jagah automated ya delta/open interest based strategy banayi ja sakti hai.
- Probability of Profit (POP) ko 75% ya usse upar rakhne ke liye Strangle ko wide kiya jata hai (jaise 0.08 delta ya usse kam par sell karna).
- Return on Investment (ROI) aur Probability of Profit (POP) ko balance karna zaroori hai; sirf high ROI (jaise 2-4% per week) ke peeche na bhag kar high POP (75%-85%) ko priority deni chahiye.
- Exchange margin benefits (hedge benefit) ka use karke combined CE aur PE positions execute ki jati hain jisse required margin kam hota hai.

## Niyam
- [new/yes] Nifty ya stocks me Short Strangle banate samay strike selection ATM ke bajaye Delta ke adhaar par karein, aur dono sides (CE aur PE) par 0.08 delta ya usse kam value wali out-of-the-money strikes select karein. | entry: Sell OTM Call and OTM Put at 0.08 delta or lower | exit: At expiry or as per risk management | stop: Not specified (use appropriate risk management)
