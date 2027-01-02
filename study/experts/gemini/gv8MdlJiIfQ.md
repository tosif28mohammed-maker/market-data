# Monthly Options Iron Condor / Modified Put Spread Strategy with Adjustments
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=gv8MdlJiIfQ · Gemini ने पढ़ा 2027-01-02 00:34 UTC

## Point-by-point
- Monthly options expiry trade setup select karein (jaise August 2026 ke shuruat me - 3rd August ko trade prepare karein 25th August expiry ke liye).
- ATM (At The Money) strike identify karein; agar ATM 50 ki series me ho aur liquidity issue ho toh usse avoid karke paas ki standard strike choose karein (jaise spot 24,549 par 24,500 ki put buy karein).
- Hedge ke liye ATM se 300 points neeche jaakar 3 lots sell karein (jaise 24,200 ki put 3 lots sell karein).
- Neeche ki or 2 neked/unhedged lots ko cover karne ke liye selling strike se aur 150 points neeche jaakar 2 lots put buy karein (jaise 24,050 ki 2 lots put buy karein).
- Adjustments rule (Market neeche jaane par): Agar market niche girta hai aur lower break-even ke paas aata hai, toh neeche ki buy ki hui put strike ko upar shift karein (jaise 24,050 ki jagah 24,100 ki put buy karein taaki downside risk khatam ho jaye).
- Adjustments rule (Market upar jaane par): Agar market upar ki taraf aata hai aur upper break-even ko cross karega, toh upar ki buy ki hui put ko square-off karke aur neeche ki strike par put buy karein (jaise 24,500 ki put square off karke 24,400 ki put buy karein).
- Exit rule:piry se theek ek din pehle (jaise 24th August ko) end of the day par position ko square off kar lein taaki last day margin requirements aur volatility spike se bacha ja sake.

## Niyam
- [twist/yes] Monthly options expiry me ATM se 300 points neeche 3 lots put sell karein, 50 points neeche ATM put buy karein, aur downside cover ke liye usse 150 points aur neeche 2 lots put buy karein | entry: ATM se 50 points neeche 1 lot put buy, 300 points neeche 3 lots put sell, aur 450 points neeche 2 lots put buy | exit: Expiry se 1 din pehle end of the day par square off karein | stop: Max defined loss around 2% of capital, managed via dynamic adjustments
