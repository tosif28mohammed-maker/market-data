# Moving Average Consolidation ChartInk Scanner Setup
स्रोत: transcript: Talent Traders · https://www.youtube.com/watch?v=TveOho08UAE · Gemini ने पढ़ा 2026-12-09 23:36 UTC

## Point-by-point
- Moving average consolidation scanner ko ChartInk par banaya gaya hai jisme 10, 20, 50, 100, aur 200 Exponential Moving Averages (EMA) ka use kiya jata hai.
- Scanner ka main maqsad price consolidation ke bajaye moving averages (jaise 20 EMA aur 50 EMA) ke beech ke gap ko track karna hai.
- Formula me absolute value (ABS function) ka use karke 20 EMA aur 50 EMA ke difference ko 50 EMA se divide kiya jata hai taaki percentage gap nikala ja sake.
- Condition rakhi gayi hai ki do moving averages ke beech ka absolute percentage difference 1% se kam (< 0.01) hona chahiye.
- Pichle 20 trading sessions (last 20 candles) ke liye COUNT function ka use kiya jata hai taaki yeh check kiya ja sake ki pichle 20 dino se moving averages ek tight range yaani 1% ke andar consolidated hain ya nahi (equals number 20).
- Multiple moving average pairs ko compare kiya jata hai: jaise 20 EMA vs 50 EMA, 50 EMA vs 100 EMA, aur 100 EMA vs 200 EMA.
- Jab moving averages mein lambe samay tak tight consolidation hoti hai, toh uske baad moving average expansion (gap badhna) hota hai jo kisi bhi direction (upside ya downside) mein bade trend ya breakout ka sanket deta hai.
- Daily time frame par is scanner ko run karke aise stocks ko filter kiya jata hai jinke moving averages pichle 20 dino se ek dusre ke behad paas (tight range) hain.

## Niyam
- [new/yes] Daily timeframe par 20 EMA aur 50 EMA ke beech ka absolute percentage difference pichle 20 dino se lagatar 1% se kam (< 0.01) hona chahiye | entry: Moving average expansion hone par breakout ki direction mein entry lein | exit: Trend ya expansion samapt hone par exit karein | stop: number nahi diya
