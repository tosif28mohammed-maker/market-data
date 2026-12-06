# Nifty Option Selling Strategy | Dual Expiry Setup with Time Based Adjustments
स्रोत: transcript: Option Seekho Academy · https://www.youtube.com/watch?v=4UhOlBNtCkw · Gemini ने पढ़ा 2026-12-06 17:20 UTC

## Point-by-point
- Strategy timing: Mahine ke pehle trading din (first trading day of the month) dopahar 3:00 PM par Nifty me enter karein.
- Four-leg structure (Dual Expiry Calendar + Call Spread):
- Leg 1: Current monthly expiry ka 200 points OTM Put option 2 lots SELL karein.
- Leg 2: Next monthly expiry ka 200 points OTM Put option 2 lots BUY karein (calendar hedge).
- Leg 3: Current monthly expiry ka 500 points OTM Call option 1 lot BUY karein.
- Leg 4: Current monthly expiry ka 900 points OTM Call option 1 lot SELL karein (bull call spread to capture upside).
- Conditional Downside Adjustment: Agar market girkar downside breakeven ke paas aaye, toh current monthly expiry ka 1 lot Put option buy karein jo sold strike se 600 points aur OTM ho (jaise 22200 short se 21600 PE buy). Agar market dobara reverse kare toh is bought hedge leg ko exit karein.
- Time-based Adjustment: Mahine ki second-last weekly expiry (monthly expiry se theek pehle wali weekly expiry) ke din sold 2-lot Put me se 1 lot exit (square-off) kar dein taaki expiry week me gamma/downside risk khatam ho jaye.

## Niyam
- [new/yes] Mahine ke pehle trading din 3:00 PM par Nifty me dual-expiry structure banayein: 2 lots current-month 200 OTM Put SELL, 2 lots next-month 200 OTM Put BUY, 1 lot current-month 500 OTM Call BUY, aur 1 lot current-month 900 OTM Call SELL karein | entry: First trading day of the month at 3:00 PM | exit: Comfortable profit par book karein ya monthly expiry tak hold karein | stop: Time-based aur hedge adjustments ke through managed, koi fixed premium stop nahi
- [new/yes] Agar market girkar downside breakeven ke paas aaye, toh current-month expiry ka 1 lot Put option buy karein jo initial short put strike se 600 points neeche (OTM) ho; reversal hone par is buy leg ko turant exit kar dein | entry: Jab Nifty spot downside breakeven level ko test kare: Buy 1 lot Put at (Short Strike - 600) | exit: Agar market dobara reverse karke upar jaye toh is extra hedge ko exit karein | stop: number nahi diya
- [new/yes] Mahine ki second-last weekly expiry (monthly expiry se theek pehle wala hafta) ke din initial 2-lot sold current-month OTM Put me se 1 lot mandatory square-off/exit kar dein | entry: Second-last weekly expiry of the month | exit: Exit 1 lot from the 2 lots short Put position (point 1 leg) | stop: number nahi diya
