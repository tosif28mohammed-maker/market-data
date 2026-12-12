# Best ATR Strategy for Day trading Forex (ATR indicator Tutorial)
स्रोत: transcript: Data Trader · https://www.youtube.com/watch?v=Qy_5SVuHmYI · Gemini ने पढ़ा 2026-12-12 11:07 UTC

## Point-by-point
- ATR (Average True Range) indicator ka upyog market ki volatility (uchal-kood) ko mapne ke liye kiya jata hai, ye trend ki direction nahi batata.
- Default setting 14 periods (candles) par ATR value dekhi jati hai jo pichli 14 candles ka average movement (pips/points) batata hai.
- Low volatility (jab ATR apne pichle lows ke paas ho) ke baad market me bade breakout ki sambhavna hoti hai.
- Breakout ki direction pata karne ke liye Heikin Ashi candles ka upyog kiya jata hai (jaise multiple green ya red candles).
- Stop-loss ko fix numbers ke bajaye ATR value ke multiples ya fractions ke roop me set kiya jata hai (jaise 1x ATR, 0.5x ATR ya 2x ATR risk tolerance ke anusaar).
- Trailing stop-loss ke liye 'Chandelier Stop' indicator ka upyog kiya ja sakta hai jo ATR par adharit hota hai.
- Money management ke tahat, agar market me volatility (ATR) zyada hai, toh position size/capital ko kam karna chahiye taki risk barabar rahe.

## Niyam
- [new/yes] Jab 30-minute chart par ATR (14 period) apne pichle relatively lowest point par pahunche (jaise example me 23 pips), toh low volatility aur aane wale breakout ki pehchaan karein, aur Heikin Ashi candles ke color (green/red) ke adhar par entry lein. | entry: Heikin Ashi candles ki direction (green for long, red for short) ke anusaar jab ATR low ho. | exit: Chandelier Stop ya target ke anusar | stop: ATR value ka multiple (jaise 1x ATR ya 0.5x ATR)
- [new/yes] Trade me stop-loss distance ko current 14-period ATR value ya uske multiple/fraction (jaise 1x ATR, 2x ATR, ya 0.5x ATR) ke roop me set karein. | entry: Signal milne par | exit: Stop-loss hit hone par | stop: ATR value * multiplier (risk tolerance ke hisaab se)
- [new/yes] Position size ya risk capital ko market ki volatility (ATR value) ke vyutkraman (inverse proportion) me adjust karein; agar ATR teen guna zyada hai, toh capital/risk ko teen guna kam kar dein. | entry: Position lete samay capital allocation me | exit: Trade exit par | stop: Not applicable
