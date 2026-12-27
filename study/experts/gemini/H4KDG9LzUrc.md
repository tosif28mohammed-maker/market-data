# Zerodha Option Chain Guide and Analysis
स्रोत: transcript: Sahi Trade · https://www.youtube.com/watch?v=H4KDG9LzUrc · Gemini ने पढ़ा 2026-12-27 20:04 UTC

## Point-by-point
- Zerodha platform me index (jaise Nifty 50) par click karke option chain open ki ja sakti hai.
- Option chain me sabhi expiry ke contracts ek hi chain me dekhne ko milte hain.
- Center strike price ATM (At-the-Money) hoti hai jo current spot price ke sabse kareeb hoti hai.
- Call (CE) ka price tab badhta hai jab market upar jata hai, aur Put (PE) ka price tab badhta hai jab market niche girta hai.
- In-the-Money (ITM) options (gray shade) me theta decay ka asar kam hota hai, isliye beginner ko ITM ya ATM me trade karna chahiye, OTM (Out-of-the-Money) avoid karna chahiye.
- Option Greeks me Delta batata hai ki index ke 1 point hilne par premium kitna hilega.
- Gamma batata hai ki Delta ki speed kitni hai aur ye expiry ke paas badhta hai (jaise gamma blast).
- Theta time decay ko darshata hai jo option buyer ka dushman hai, market na hile tab bhi premium ghata hai.
- Vega batata hai ki Implied Volatility (IV) ke 1% badalne par premium kitna badhega (IV crush bade event ke baad hota hai).
- PCR (Put-Call Ratio) total Put OI ko total Call OI se divide karke nikalta hai; PCR < 1 bearish, PCR > 1 bullish aur PCR ~ 1 neutral maana jata hai.
- Support aur Resistance ke liye open interest (OI) ko option sellers ke nazariye se dekha jata hai: jahan sabse zyada Call OI ho woh resistance aur jahan sabse zyada Put OI ho woh support hota hai.

## Niyam
- [new/partly] Option buying me beginner ko OTM avoid karke in-the-money (ITM) ya at-the-money (ATM) strike price chunni chahiye taaki theta decay ka prabhav kam ho | entry: ITM/ATM option contract on direction confirmation | exit: Target/Stoploss or expiry | stop: number nahi diya
- [new/partly] Market me support aur resistance ka pata lagane ke liye option chain me Open Interest (OI) dekhein: jis strike par sabse zyada Call OI ho use resistance aur jis strike par sabse zyada Put OI ho use support manein | entry: Support/Resistance level ke paas trade setup | exit: Opposite level ya data change hone par | stop: number nahi diya
