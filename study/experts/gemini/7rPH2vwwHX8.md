# $176,237 LEAPS Options Trading Strategy - 91% Win Rate Without Watching Charts
स्रोत: transcript: Options With Ravish · https://www.youtube.com/watch?v=7rPH2vwwHX8 · Gemini ने पढ़ा 2026-12-26 15:02 UTC

## Point-by-point
- QQQ ETF (Nasdaq 100) par 1-year (12 months) LEAPS Call option khareed kar 3-4 mahine ke holding frame me 50% profit target book karne ki strategy batayi gayi hai.
- Strategy ka main entry trigger ye hai ki jab bhi QQQ single day me 1% ya usse zyada girta hai (gap down ya intraday drop), tab 1 contract 60-delta ITM LEAPS Call khareedein.
- LEAPS options me bid-ask spread bada ho sakta hai, isliye humesha mid-price limit order ka use karke entry execute karein.
- Is strategy me kisi individual trade par hard stop-loss nahi lagaya jata kyunki backtest data ke anusaar 91% trades 3-4 mahino me 50% profit hit kar dete hain.
- Trade execute hote hi 50% profit limit par GTC (Good-Til-Cancelled) target order laga dein.
- Macro Risk Filter: Agar Federal Reserve interest rate hike cycle chala raha ho ya recession/black swan event ho (jaise 2022 bear market), toh saare LEAPS trades close karke cash me rahein.

## Niyam
- [new/yes] Jab bhi QQQ kisi ek din me 1% ya usse zyada gire (gap down ya intraday drop), tab 12 mahine (1 year) expiry wala 60 Delta ITM Call Option khareedein, aur 50% profit par GTC exit order lagayein bina kisi individual stop-loss ke. | entry: QQQ din me >= 1% girne par 60 Delta (ya 60-65 delta) wala 12-month LEAPS Call Option mid-price limit order par khareedein. | exit: Option premium par 50% profit achieve hone par GTC order se exit karein. | stop: number nahi diya (is strategy me individual trade stop-loss use nahi hota)
- [new/partly] Agar Fed rate hike cycle ya severe recession/black swan event se prolonged bear market start ho (jaise 2022 me hua), toh saari LEAPS positions close karke cash hold karein aur market stabilize hone tak trailing campaign pause karein. | entry: Macro headwinds aur rate hike cycle khatam hone ke baad buying campaign resume karein. | exit: Fed rate hike cycle ya recession confirmation par sabhi existing long LEAPS positions exit karein. | stop: number nahi diya
