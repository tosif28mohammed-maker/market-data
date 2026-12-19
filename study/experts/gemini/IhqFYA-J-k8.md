# Call Butterfly Strategy with Dynamic Adjustments in Nifty Options
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=IhqFYA-J-k8 · Gemini ने पढ़ा 2026-12-19 01:47 UTC

## Point-by-point
- Nifty index par positional options strategy (Call Butterfly) banate hain expiry se kuch weeks pehle, jaise July 1 ko 28 July expiry ke liye.
- Entry structure: ATM/near-ATM ki ek Call buy karo, uske upar double quantity me (2 lots) OTM Call sell karo, aur uske aur upar ek aur OTM Call buy karo (jaise 24000 CE buy, 24400 CE sell x2, 24800 CE buy).
- Capital requirement: Positional spread trade ke liye kam se kam 3 lakh se 4.5 lakh rupaye lagte hain.
- Target / Profit Booking: Jab total invested capital ka 2.5% ya 3% (ya lagbhag 6,000 se 10,000 rupaye) profit mil jaye, tab trade se exit kar lena chahiye.
- Adjustment 1 (Market downside move): Agar market neeche jaye, toh sold call ya lower strike ko 100 points neeche shift karke downside risk ko neutralize kiya ja sakta hai.
- Adjustment 2 (Market upside move / Profit protection): Jab trade me accha profit hone lage aur market upar ja rahi ho, toh long OTM call ko neeche ke strike par shift karke (jaise 24800 se 24700 ya 24650 par) upside risk ko kam ya zero kiya ja sakta hai.
- Blue line / Simulator tracking: Positional trade me intraday swings ke bajaye 'blue line' (P&L curve/expiry line) ko dekhte hue decision lena chahiye, aur expiry tak wait kiye bina profitable hone par pehle hi exit karna behtar hai.

## Niyam
- [new/yes] Nifty par Call Butterfly banao: Ek OTM/ATM Call buy karo, double quantity me OTM Call sell karo, aur aur upar ek OTM Call buy karke hedge karo | entry: Expiry se lagbhag 4 hafte pehle ATM ya near-ATM strike ki 1 Call buy, 400 points upar 2 Calls sell, aur 800 points upar 1 Call buy | exit: 2.5% to 3% capital profit hone par ya target milne par exit karein | stop: Max loss limit ya blue line/break-even breach hone par ya dynamic adjustment dwara risk zero karein
- [new/yes] Call Butterfly me market unfavorable move par ya profit protect karne ke liye long OTM strikes ko paas shift karke risk kam karein | entry: Pehle se chal rahe Call Butterfly trade me jab market tezi se upar ya neeche jaye | exit: Adjusted spread ke baad target ya profit book karke exit karein | stop: Adjustments ke zariye max risk ko minimize ya zero karein
