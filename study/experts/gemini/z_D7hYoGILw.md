# How to BACKTEST on Trading View?
स्रोत: transcript: Booming Bulls · https://www.youtube.com/watch?v=z_D7hYoGILw · Gemini ने पढ़ा 2026-12-09 07:19 UTC

## Point-by-point
- Strategy backtesting ko copy ya Excel me record karein: Date, time, day, trade type (long/short), stop-loss ($ aur percentage me), target ($ aur percentage me), aur result (target hit ya stop-loss hit).
- Gold ya kisi bhi market me random ya apni strategy ke 6 mahine ya 1 saal ka historical data manually ya Excel me nikal kar analyze karein.
- Bank Nifty ya Index/Commodity intraday trades me time-frame filter lagayein: jaise 9:15 AM ya 12:30 PM ke trades ka win-rate aur stop-loss/target ratio check karein; agar win-rate kharab ho (jaise zyadatar stop-loss hit ho rahe hon) to us waqt trade lena band kar dein.
- Trading days par day-wise filter lagayein: jaise Bank Nifty ya specific strategy me Monday aur Friday ke trades ka win-rate agar bahut kam ho to unhein avoid karein, aur jis din (jaise Wednesday) win-rate sabse behtar (jaise >70%) ho, us din position size / capital badha kar trade karein.
- Gold trading me session-wise aur time-candle filter use karein: jaise 6:00 PM se 7:00 PM (Pre-New York / US market open hone se pehle) ke time-frame ka data test karein, aur agar target-to-SL ratio behtar ho (jaise 17 targets vs 9 SL), toh us samay aggressive position lein.
- Kam se kam 90 din ka data nikal kar pattern analyze karein, aur agar pattern kaam kare toh aur 90 din ka data test karke apni strategy aur timing ko refine karein.

## Niyam
- [new/yes] Bank Nifty ya Intraday strategies me 9:15 AM ke opening time-slot ke trades ko avoid karein agar historical data me us slot ka stop-loss ratio target se zyada ho | entry: Avoid entry at 9:15 AM if backtest shows poor win-rate | exit: N/A | stop: N/A
- [new/yes] Day-of-the-week filter lagakar sirf unhi dino trade karein jiska historical win-rate 70% ya usse zyada ho (jaise Wednesday) aur kam win-rate wale dino (jaise Monday/Friday) trade band rakhein | entry: Enter only on high win-rate weekdays identified via backtesting | exit: As per strategy target/SL | stop: As per strategy rule
- [new/yes] Gold ya Forex trading me 6:00 PM se 7:00 PM (Pre-New York session) ke time-window me backtested high win-rate milne par position size badha kar trade karein | entry: Take strategy entry during 6-7 PM pre-US market slot | exit: Target hit | stop: Fixed stop-loss based on strategy
