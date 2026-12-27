# Zerodha Option Chain Guide & Analysis
स्रोत: transcript: Sahi Trade · https://www.youtube.com/watch?v=H4KDG9LzUrc · Gemini ने पढ़ा 2026-12-27 17:52 UTC

## Point-by-point
- Zerodha me index search karke Nifty 50 ya Bank Nifty ki option chain open ki ja sakti hai.
- Option chain me alag-alag expiry dates ke contracts ek sath milte hain.
- Call Option (CE) tab buy karein jab bullish view ho (market upar jaane ki ummeed ho), aur Put Option (PE) tab buy karein jab bearish view ho (market niche girne ki ummeed ho).
- At-The-Money (ATM) strike price wo hoti hai jo current market price ke sabse kareeb hoti hai aur option chain me highlight hoti hai.
- In-The-Money (ITM) options grey shade me aur Out-of-The-Money (OTM) options white shade me dikhte hain.
- Delta batata hai ki index me 1 point ki halchal hone par option ka premium kitna badhega ya ghatega (jaise 0.54 delta matlab 100 points Nifty move hone par 54 points premium hilna).
- Gamma batata hai ki Delta ki speed kitni teji se badlegi; expiry ke paas gamma badhta hai jisse zero-hero ya bade spikes aate hain.
- Theta (Time Decay) option buyer ka dushman hai; agar market kahin bhi na chale aur expiry paas ho tab bhi theta ki wajah se premium gajta/girta hai.
- Vega batata hai ki Implied Volatility (IV) me 1% badhotari hone par premium kitna badhega.
- Beginners ko OTM options avoid karke ATM ya ITM options me trade karna chahiye kyunki wahan theta decay ka asar kam hota hai aur margin/risk behtar managed hota hai.
- PCR (Put-Call Ratio) total put open interest ko total call open interest se divide karke nikaala jata hai; PCR 1 se kam bearish, 1 se zyada bullish aur 1 ke paas neutral market darshata hai.
- Option chain me sabse zyada OI (Open Interest) jahan call side ho use strong resistance aur jahan put side ho use strong support mana jata hai (seller ke nazariye se).
- Open interest data bahut teji se badalta hai isliye position ke dauran data ko continuously monitor karte rehna chahiye.

## Niyam
- [new/yes] Avoid trading out-of-the-money (OTM) options as a beginner; trade in-the-money (ITM) or at-the-money (ATM) options to lower the impact of theta decay. | entry: Buy ITM or ATM options based on direction | exit: Not specified | stop: Not specified
- [new/yes] Identify key support levels using heavy Put Open Interest (OI) strikes and resistance levels using heavy Call Open Interest (OI) strikes in the option chain. | entry: Take trades near support/resistance derived from highest Open Interest (OI) | exit: Monitor OI data continuously for rapid changes | stop: Not specified
