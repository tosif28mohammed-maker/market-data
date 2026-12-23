# Short Strangle Strategy in Hindi | Option Selling Rules + Adjustment | Nifty
स्रोत: transcript: Theta Gainers · https://www.youtube.com/watch?v=NqlaqMvPjO8 · Gemini ने पढ़ा 2026-12-23 02:59 UTC

## Point-by-point
- Nifty par short strangle 45 se 50 DTI (Days to Expiry) pehle deploy karein, jismein lagbhag Rs 100 premium wala Call aur Rs 100 premium wala Put becha jata hai.
- Naked short strangle ke liye lagbhag 1.7 lakh se 2.2 lakh tak ka margin lagta hai, lekin risk manage karne ke liye 3x capital yani lagbhag Rs 5 lakh use karna chahiye taaki capital par Value at Risk (VaR) 10-15% se zyada na ho.
- Profit target aur Stop-loss dono shuruat ke total premium ke barabar (jaise lagbhag Rs 13,000) hote hain; jo pehle hit ho uske sath exit karein.
- Adjustment ka pehla niyam: Jab total profit ka lagbhag 10% (jaise Rs 1,300 se Rs 1,500) ka loss dikhne lage, tab jo side profit mein hai use book karke doosri taraf ke current active premium ke barabar naya option sell karein taaki position wapas strangle ban jaye.
- Agar market mein tez movement ki wajah se loss badhkar lagbhag Rs 8,000 tak pahunch jaye ya position adjust karte-karte dono taraf ke premiums pass aa jayein aur wo ek Short Straddle mein convert ho jaye, toh straddle ke rules ke mutabiq manage karein ya phir maximum SL limit (jaise Rs 13,000 se Rs 16,000) hit hone par poori trade se exit kar lein.

## Niyam
- [new/yes] Nifty par 45-50 DTE par Rs 100 premium ke OTM Call aur OTM Put bech kar short strangle banayein, jismein profit target aur stop-loss initial total premium ke barabar hota hai. | entry: Sell OTM Call and OTM Put each having approximately Rs 100 premium at 45-50 DTE | exit: Exit when initial total premium profit target or stop-loss limit is reached | stop: Initial total premium collected (e.g., approx Rs 13,000)
- [new/yes] Short strangle mein 10% profit loss (jaise Rs 1,300 - Rs 1,500) hone par winning side ko book karein aur losing side ke barabar naya option bech kar strangle ko re-center karein. | entry: Book profitable leg and sell new OTM option matching the opposite leg's premium when 10% loss occurs | exit: Exit trade if total loss reaches initial premium amount (approx Rs 13,000-16,000) | stop: Total initial premium value
