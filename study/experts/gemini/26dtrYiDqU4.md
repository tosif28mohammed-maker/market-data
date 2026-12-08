# Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy
स्रोत: transcript: Rajesh Sriwastava - Derivatives Trader · https://www.youtube.com/watch?v=26dtrYiDqU4 · Gemini ने पढ़ा 2026-12-08 06:11 UTC

## Point-by-point
- Combined Option Premium VWAP Strategy: Options selling (Straddle/Strangle, 2-leg to 6-leg) strategy mein combined option premium ke VWAP ko entry/exit trigger ki tarah use kiya jata hai.
- Entry Rule: Jab combined option premium VWAP ke neeche trade karne lage, tab short option (sell straddle/strangle) position banayein.
- Time Filter Confirmation (5-10 Mins): Instant cross par entry ya exit na karein. Combined premium ko VWAP ke neeche kam se kam 5-10 minute trade hone dein tabhi short entry lein. Similarly exit ke waqt agar premium VWAP ke upar jaye to turant exit na karein, thoda waqt sustain hone par hi exit karein taaki fakeout se bacha ja sake.
- Gap Filter on Non-Expiry Days: Entry price aur VWAP ke beech ka gap check karein. Non-expiry days par agar gap bohot bada hota hai (e.g. >5%), toh historical backtest ke mutabiq loss ka risk badhta hai. Non-expiry days par large gap par trade avoid karein.
- Thursday Expiry Day Exception: Thursdays (expiry day) par large gap threshold apply na karein. Backtest data se pata chalta hai ki Thursday ko VWAP aur combined price ke beech 200+ points ka bada gap hone par bhi strategy accha profit deti hai.
- Metal Stocks Macro Relationship: Indian metal sector stocks ka performance US market/economy se directly linked hai. Agar US weak hai toh Indian metal stocks outperform nahi karte.
- Low VIX Caution for Option Sellers: Low VIX environment mein short option selling bina careful risk management ke nuksandeh ho sakti hai.

## Niyam
- [new/yes] Sell combined option premium (Straddle/Strangle) when combined price trades below its option VWAP for 5-10 minutes, and exit when it sustains above VWAP. | entry: Jab 2-leg ya multi-leg combined option premium अपने VWAP ke neeche cross kare aur 5 se 10 minute tak VWAP ke neeche sustain/trade kare, tab short straddle/strangle enter karein. | exit: Jab combined option premium VWAP ke upar cross karke kuch minute sustain kare, tab position exit karein. | stop: number nahi diya (VWAP ke upar price sustain hona hi exit/stop loss ka kaam karta hai)
- [new/yes] Non-expiry days par combined option premium aur VWAP ke beech bada gap (e.g., >5%) hone par short option trade avoid karein. | entry: Monday, Tuesday, Wednesday aur Friday par tabhi enter karein jab entry price aur VWAP ke beech ka gap threshold limit (jaise 5%) ke andar ho; bada gap hone par trade skip karein. | exit: Standard VWAP cross confirmation exit. | stop: number nahi diya
- [new/yes] Thursday expiry day par option combined premium aur VWAP ke beech ka gap kitna bhi bada ho (e.g. 200+ points), gap filter ignore karke VWAP breakdown par short entry lein. | entry: Thursday expiry day par jab combined option premium VWAP ke neeche sustain kare, tab short entry lein chahe current price aur VWAP me bada gap hi kyu na ho. | exit: VWAP ke upar price sustain hone par exit karein. | stop: number nahi diya
- [new/no] US market/economic weakness ke dauran Indian metal sector stocks me aggressive long positions lene se bachein. | entry: US market/economy ke weak rehne par Indian metal stocks ko buy/long na karein. | exit: number nahi diya | stop: number nahi diya
