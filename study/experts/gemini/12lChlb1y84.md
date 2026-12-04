# Zero-Cost Monthly Bullish Option Strategy (Bull Call Spread + Far OTM Short Put + Long Put Hedge)
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=12lChlb1y84 · Gemini ने पढ़ा 2026-12-04 11:21 UTC

## Point-by-point
- Month ke shuruat (1st of month / starting of monthly cycle) me Nifty monthly expiry par trade execute karein.
- Step 1: OTM Call buy karein (jaise Nifty 23,000 spot par 23,500 CE buy karein).
- Step 2: Buy Call se 200 point upar ki Call sell karein (jaise 23,700 CE sell) jisse Bull Call Spread bane aur maximum debit limit me rahe.
- Step 3: Bull Call Spread ke debit cost ko zerofy/cover karne ke liye spot price se ~2000 point (8-8.5%) neeche ki Monthly Put sell karein (jaise 21,000 PE sell). Isse trade Net Credit ban jata hai.
- Step 4 (Protection & Margin Reduction): Far downside risk ko cap karne aur margin 1.65 Lakh se ghata kar 1.28-1.31 Lakh karne ke liye, sold put se 300-400 point neeche ki Put (jaise 20,600/20,700 PE) buy karein.
- Management Rule 1: Upside me market kitna bhi upar jaye, koi loss nahi hoga aur max profit capture hoga.
- Management Rule 2: Sold PE ka premium jab drop hokar nominal (jaise ₹6-7) reh jaye, to use early square-off karke downside risk completely eliminate kar dein.
- Management Rule 3: Jab total max profit ka ~85-90% achieve ho jaye (jaise ₹15,000 me se ₹13,000-14,000 profit), to remaining small premium ke liye expiry tak hold na karke trade exit kar lein.

## Niyam
- [new/yes] Monthly cycle ke shuruat me Bull Call Spread (200 pts width) buy karein aur uske debit ko cover karne ke liye spot se 8-8.5% OTM Short Put sell karein (with far OTM Long Put hedge for margin reduction & risk cap). | entry: Month ke start me spot se ~500 pt OTM Call buy, 200 pt upar OTM Call sell, spot se ~2000 pt (8-8.5%) OTM Put sell, aur sold put se 300-400 pt neeche Put buy. | exit: Max profit ka 85-90% achieve hone par ya expiry close aane par trade square-off karein. | stop: Downside break-even level breach hone par adjustment ya exit karein; required margin ~1.28-1.31 Lakh per lot.
- [new/yes] Option position me short put leg ka premium jab ₹6-7 tak decay ho jaye to sold put leg ko early square-off karke downside risk completely eliminate karein aur minimum profit locked-in rakhein. | entry: Jab multi-leg option strategy active ho aur market bullish move kar chuki ho. | exit: Sold Put leg price <= ₹6.70 par square off. | stop: number nahi diya
- [new/yes] Positional option strategy me jab total potential max profit ka ~85-90% target meet ho jaye to expiry day tak small remaining premium ke liye hold karne ke bajaye position book karke exit karein. | entry: Existing profitable multi-leg position. | exit: Jab unrealized profit theoretical max profit ka 85-90% touch kare (jaise ₹15,000 me se ₹13,500-14,000). | stop: number nahi diya
