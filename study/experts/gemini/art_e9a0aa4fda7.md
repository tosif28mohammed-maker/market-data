# Bhavcopy report analysis
स्रोत: transcript: TradingQnA (article) · https://tradingqna.com/t/bhavcopy-report-analysis/199786 · Gemini ने पढ़ा 2026-12-11 01:46 UTC

## Point-by-point
- Bhavcopy, delivery, aur index snapshot reports par adharit analysis me data cleaning aur historical mapping ki zaroorat hoti hai.
- Efficient Market Hypothesis (EMH) ke mutabiq large-cap benchmarks random walk ke kareeb hote hain jabki mid-cap, small-cap aur derivatives me non-random patterns mil sakte hain.
- Bhavcopy analysis ki kai samasyaein hain: ye day-end summary hoti hai (intraday data nahi hota), news items ko cross-match karna padta hai, aur long-term data me mismatch aa sakta hai.
- Corporate actions (splits, bonuses, demergers) ke ex-dates par raw prices aur previous close jump karte hain, isliye history adjust karni padti hai.
- Look-ahead bias se bachne ke liye bhavcopy aur delivery data jo close ke baad aate hain, unka signal agle session ke open se hi test karna chahiye.
- Survivorship bias se bachne ke liye aaj ki list nahi balki har date par jo index ya sector membership thi, wahi use karni chahiye.
- Testing ke liye data ka ek hissa (jaise pichle 6 mahine) bilkul untouched rakhein aur idea ko sirf aakhir me check karein.
- Backtesting me brokerage, taxes aur slippage zaroor shamil karein, aur kam se kam ek rough market phase cover karne ke liye lamba data rakhein.
- ISIN code permanent nahi hota; face value change (split ya consolidation) hone par ISIN change ho jata hai (jaise Interarch Building Solutions ka 30 November 2026 ko Rs 10 se Rs 2 split hone par naya ISIN aaya).
- Symbol bhi permanent nahi hota aur company ka naam badalne par change ho jata hai.
- Database me ISIN ya symbol ke bajaye har company ko ek internal unique ID dein aur ek mapping table (id, symbol, ISIN, valid from, valid to) banayein.
- Exchanges har change ki jaankari circulars (jaise 'Change in ISIN' ya 'New ISIN Number') ke zariye kuch din pehle dete hain.
- Raw data ko alag aur adjusted price/volume data ko alag maintain karein, aur combined NSE/BSE data me NSE prices ko priority aur BSE ko fallback rakhein.

## Niyam
- [new/yes] Corporate actions (splits, bonus, demerger) ke ex-dates par historical prices aur indicators ko adjust karein aur signals ko hamesha agle trading day ke opening price par test karein | entry: Next trading day open | exit: Number nahi diya | stop: Number nahi diya
