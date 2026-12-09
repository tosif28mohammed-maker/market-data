# Iron Condor for a Range-Bound NIFTY | Neutral Strategies #1
स्रोत: transcript: Ezyoptions · https://www.youtube.com/watch?v=Ah3zqdKpupk · Gemini ने पढ़ा 2026-12-09 00:15 UTC

## Point-by-point
- Iron Condor structure: Market ke dono taraf ek credit spread banaya jata hai (upper side par Bear Call Spread aur lower side par Bull Put Spread) jinki expiry same hoti hai.
- Structure breakdown (Nifty example): 24,150 Call sell (₹122.25) aur 24,250 Call buy (₹91.90) [100-point Call wing]; 23,850 Put sell (₹93.10) aur 23,750 Put buy (₹72.75) [100-point Put wing].
- Net credit received: (122.25 + 93.10) - (91.90 + 72.75) = 50.70 points (~₹3,296 per lot at 65 lot size).
- Worst-case max loss: Wing width (100 points) minus Net credit (50.70 points) = 49.30 points (~₹3,205 per lot). Dono spreads me se expiry par sirf ek hi side loss me ja sakti hai.
- Breakevens: Sold put strike minus net credit (23,850 - 50.70 = 23,799) aur Sold call strike plus net credit (24,150 + 50.70 = 24,201), kul 401 points ka profit range.
- Wings ka maqsad position sizing define karna hai: Uncapped strangle me worst-case loss ka koi fixed number nahi hota, isliye unme accurate position sizing calculate karna mushkil hota hai. Outer hedge legs (wings) worst-case loss ko define karte hain.
- IV / Volatility risk: Price short strikes ke range ke andar rehne ke bawajood agar implied volatility (IV) tezi se badhti hai, to expiry se pehle position MTM loss dikha sakti hai.
- Credit vs Odds warning: Agar Iron Condor me net credit worst-case loss se zyada mil raha ho (jaise ₹3,296 credit vs ₹3,205 risk), to ise gift samajhne ke bajaye kam probability of profit (tight room) ki warning samjhein. Safety hamesha credit aur space/room kam karke aati hai.
- Margin trap: Defined risk hone ke karan exchange kam margin leta hai, jisse trader over-leverage ho kar zaroorat se zyada lots trade kar dete hain ('Defined isn't the same as small').

## Niyam
- [new/no] Iron Condor me outer long wings ka primary purpose worst-case maximum loss ko ek fixed rupee number dena hai, taaki account equity ke mutabiq precise mathematical position sizing ki ja sake. | entry: Unhedged Short Strangle bechne ke bajaye dono taraf outer legs (wings) buy karke Iron Condor banayein | exit: Expiry par ya risk limit hit hone par | stop: Fixed wing width minus premium collected (worst case loss per lot)
- [new/yes] Jab Iron Condor me net credit received worst-case max loss se bada ho (Credit > Max Risk), to ise favorable edge ke bajaye low probability of profit (tight breakeven range) ki warning man kar sizing aggressive na karein. | entry: Jab Net Credit >= 50% of Wing Width | exit: number nahi diya | stop: number nahi diya
- [new/partly] Iron Condor hold karte samay Implied Volatility (IV) spike filter dhyan me rakhein: Underwriter range ke andar rehne par bhi IV shoot hone se interim MTM loss dikhega, isliye exit decisions sirf spot price par nahi IV sensitivity par bhi monitor karein. | entry: Range-bound expectation par Iron Condor enter karne ke baad | exit: number nahi diya | stop: number nahi diya
