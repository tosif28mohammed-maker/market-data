# High VIX strategy | fully hedged iron condor | weekly option selling strategy | nifty strategy p4
स्रोत: transcript: Neu Markets · https://www.youtube.com/watch?v=hAaWO4jyHPM · Gemini ने पढ़ा 2026-12-26 19:30 UTC

## Point-by-point
- Strategy Type: Fully hedged Calendar Iron Condor deployed on weekly Nifty options combining a current-week Iron Condor and a next-week Long Strangle.
- Deployment Timing: Expiry ke agle din (aamtaur par Friday) subah 10:30 AM se 11:30 AM ke beech (reference 11:00 AM), jab initial opening volatility shaant ho jaye.
- Leg 1 (Current Week Sell): Current week expiry me 0.17 Delta ke aas-paas ka Call aur Put option sell karein (dono taraf premiums balance/close hone chahiye).
- Leg 2 (Current Week Wings Buy): Sold strike se 200 point door OTM Call aur Put buy karein pehle safety layer ke liye (max loss cap karne ke liye).
- Leg 3 (Next Week Calendar Hedge): Next week expiry me jayein aur jo premium current week ke bought legs ka tha (ya uske just neeche ka delta/premium), wahi Call aur Put next week me buy karein.
- Adjustment / Stop-Loss Rule: Agar sold leg ka premium double (2x) ho jaye: Put side double hone par poori Put side exit karein; Call side double hone par poori strategy band karke wapas re-deploy karein.
- Exit & Target Rule: Strategy ko expiry day tak bilkul hold na karein (gamma risk se bachne ke liye). Agar Friday ko 2:00 PM - 3:00 PM tak ~1% return mil jaye toh profit book karke exit karein; 3:00 PM ke baad position bina zaroorat hold na karein.

## Niyam
- [twist/yes] Nifty weekly options me expiry ke agle din (Friday) 11:00 AM par current-week 0.17 delta Call/Put sell karein, 200 pt OTM Call/Put buy karein, aur next-week me current bought wings ke premium ke barabar Call/Put buy karke calendar hedge banayein; sold premium double hone par exit/redeploy karein aur ~1% return milne par Friday 3:00 PM se pehle nikal jayein. | entry: Expiry ke agle din (aamtaur par Friday) 10:30-11:30 AM (11:00 AM ideal) par: Current week 0.17 delta Call aur Put sell; current week 200-points OTM Call aur Put buy; next week expiry me current bought wings ke premium ke similar strike ka Call aur Put buy. | exit: Expiry day tak hold na karein gamma risk ke karan. Friday ko 2:00 PM - 3:00 PM ke beech ~1% return milne par square-off karein; 3:00 PM ke baad hold na karein. | stop: Agar kisi bhi sold leg ka premium double (~2x) ho jaye: Put side par poori put side exit karein, Call side par poori strategy exit karke redeploy karein.
