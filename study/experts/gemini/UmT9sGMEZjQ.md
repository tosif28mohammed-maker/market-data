# High VIX Iron Condor Strategy with Multi-Level Hedging and Adjustments
स्रोत: transcript: Neu Markets · https://www.youtube.com/watch?v=UmT9sGMEZjQ · Gemini ने पढ़ा 2026-12-26 03:59 UTC

## Point-by-point
- High VIX environment me weekly options ke sath Iron Condor deploy karein. Expary ke next day morning ki volatility settle hone ke baad (around 10:00 AM to 12:00 PM) ise execute karein.
- Main engine: Call aur Put dono taraf 0.17 Delta (ya lagbhag 75 premium ya usse kam) ke options sell karein.
- First level of hedging (Iron Condor): Sold leg se 200 points door option buy karein taaki max loss define ho sake.
- Second level of hedging: Next week ki expiry me sold leg ke barabar ya usse kam premium (jaise put side 53.5 ya usse kam, call side 40.5 ya usse kam) ka option buy karein.
- Third level of hedging (Optional): Current week me 10 ya 5 premium ka option buy karke graph ko steep aur extra safe banayein. Ise discretionary rakhein ya overnight/weekend risk se bachne ke liye use karein.
- Upside adjustment: Agar market upar jata hai aur Call side ka sold premium apne initial premium ke 2.2x se zyada ho jata hai, ya agar strategy me 3.5% se zyada ka max loss dikhne lage, toh poori strategy book karke naya setup deploy karein.
- Downside adjustment: Agar market niche girta hai aur Put side ka sold premium initial 75.3 se double (155+) ho jata hai, toh saare Put legs ko exit kar dein aur sirf Call side ko manage karein.
- Single-sided adjustment reference: Jab Put legs hata diye jayein aur single credit spread bache, tab adjustment ke samay ka premium (jaise 23.7) ko reference banayein. Agar yeh premium double ho jaye toh poori strategy exit karke naya deploy karein, aur agar half ho jaye toh roll karein.
- Overnight protection (3:15 PM adjustment): Agar market me gap up/down ka dar ho aur Wednesday/Thursday ko position bachi ho, toh current buy leg se 100 points door ek aur extra hedge buy kar lein aur agli subah use hata dein.
- Rolling condition (Friday/Monday): Friday tak ya Monday ko agar rolling karni ho toh 0.9 Delta ke niche ka sell karein aur 200 points ki jagah 150 points door buy karke safeguard karein. Monday ke baad fresh weekly deployment avoid karein.

## Niyam
- [twist/yes] High VIX environment me weekly expiry ke next day 10:00 AM se 12:00 PM ke beech 0.17 Delta ke Call aur Put options sell karein aur 200 points door options buy karke Iron Condor banayein | entry: Expiry ke agle din 10:00 AM - 12:00 PM, 0.17 Delta sell, 200 points away buy | exit: Strategy rules ya stop loss ke anusaar | stop: 3.5% maximum portfolio/strategy loss ya sold premium 2.2x hone par
- [new/yes] Double-level hedging ke liye current week ke sell leg ke premium ke barabar ya usse kam premium wala next week expiry ka option buy karein | entry: Current week ke sold premium ke barabar ya usse kam premium next week expiry me buy karein | exit: Expiry ya trend change par | stop: number nahi diya
- [new/yes] Downside single-sided adjustment ke baad reference premium ke double hone par poori strategy exit karein aur half hone par roll karein | entry: Put side exit ke baad bache credit spread ka premium reference banayein | exit: Reference premium 2x hone par full exit | stop: Reference premium ka 2x hona
- [new/yes] Overnight gap risk se bachne ke liye 3:15 PM ke baad current buy leg se 100 points aur door ek extra hedge buy karein aur agle din subah hata dein | entry: 3:15 PM ke baad current buy leg se 100 points door option buy | exit: Agli subah market open hote hi extra hedge ko square off karein | stop: number nahi diya
