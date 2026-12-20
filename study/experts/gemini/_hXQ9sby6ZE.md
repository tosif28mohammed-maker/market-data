# Monthly Options Ratio Spread / Iron Butterfly-like Adjustment Strategy with Put Spread
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=_hXQ9sby6ZE · Gemini ने पढ़ा 2026-12-20 14:42 UTC

## Point-by-point
- Mahine ke pehle din (jaise Monday subah 9:30 AM) par current index/market price ke aadhar par monthly expiry ka option trade banayein.
- Put spread ke liye: Ek OTM put buy karein (jaise 24,500 PE), uske neeche do ya teen lot sell karein (jaise 24,100 PE ke 3 lots), aur usse bhi neeche ek ya do lot buy karke risk cover karein (jaise 23,900 PE ya 24,050 PE), jisse initial risk limited rahe.
- Sell strike aur buy strike ke beech ki doori aur ratio aisi rakhein ki risk-reward ratio behtar mile (jaise 1:8.5 tak ka max profit potential).
- Jaise-jaise mahina aage badhe aur expiry kareeb aaye (last week me pravesh karte samay), agar trade me profit ho raha ho toh risk ko kam karne ya profit lock karne ke liye OTM buy/sell legs ko andar ki taraf (against market movement ya favorable direction me) shift karein.
- Adjustments ke dauran agar market opposite direction me jaye ya profit badhe, toh profitable leg ko square-off karke nayi strike par position banayein taaki downside risk zero ho jaye aur minimum profit lock ho sake.

## Niyam
- [new/yes] Mahine ke pehle trading day subah 9:30 AM par current index level se OTM put buy karein, uske neeche 3 lot OTM put sell karein, aur uske neeche protective put buy karke positional ratio spread banayein. | entry: Buy 1 lot OTM Put, Sell 3 lots lower OTM Put, Buy 1-2 lots further OTM Put | exit: Square off on expiry or when target/profit lock is achieved in the last week of the month | stop: Managed via dynamic strike adjustments or shifting legs to eliminate upper/lower loss
