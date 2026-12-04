# Nifty Monthly 1:4 Hedged Put Ratio Spread Strategy with Weekly Protection
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=3Fle1TXY_gQ · Gemini ने पढ़ा 2026-12-04 11:21 UTC

## Point-by-point
- Positional Monthly Put Ratio Spread setup: Nifty monthly expiry ke shuruat me (month ke pehle Monday ko 9:30 AM par) 1 lot near OTM Put Buy (~150 pts below spot) aur 4 lots far OTM Put Sell (~700-900 pts below spot) karke zero upside risk aur ~900 pts downside safety buffer wala trade banayein.
- Margin Optimization & Tail Risk Protection: Margin requirement ko ~4.3 Lakhs se ghata kar ~2.1 Lakhs (lagbhag 50% kam) karne aur extreme crash se bachne ke liye 3 lots far OTM Weekly Puts (~1200+ pts below spot) buy karein.
- Weekly Hedge Roll-Over Rule: Margin shortfall penalty se bachne ke liye weekly long hedge puts ko expiry se 1 din pehle (Wednesday 3:30 PM ke paas) agle hafte ki weekly/monthly expiry par roll over karein.
- Target & Exit Execution: Monthly deployed capital par 2% se 5% net profit milne par position complete square-off karein. Theoretical max profit ka intazar na karein.
- Profit Lock Adjustment: Jab shorted options ka premium 50-70% tak gir jaye ya expiry nazdeek ho, tab long put leg ko spot ke paas shift karke upside aur downside dono taraf profit lock karein.

## Niyam
- [new/yes] Nifty Monthly 1:4 Hedged Put Ratio Spread with Far OTM Weekly Hedges: Month ke pehle Monday 09:30 AM par Nifty spot se ~150 pts OTM Monthly Put (1 lot) Buy karein, ~700-900 pts OTM Monthly Put (4 lots) Sell karein, aur margin 50% kam karne ke liye ~1200+ pts OTM Weekly Put (3 lots) Buy karein; weekly hedge ko har hafte expiry se 1 din pehle roll-over karein aur 2%-5% portfolio profit par exit karein. | entry: Month ke pehle Monday ko 09:30 AM IST par Nifty Monthly expiry me 1 lot Put Buy (Spot - 150), 4 lots Put Sell (Spot - 750/900), aur 3 lots Weekly Put Buy (Spot - 1250). | exit: Deployed capital par 2% se 5% target profit aane par ya expiry week me short options ka decay fully milne par complete position exit karein. | stop: Downside breakeven level (Spot - 900 pts) breach hone par ya spot price short strike ke 150-200 points paas aane par short options square-off / adjust karein.
