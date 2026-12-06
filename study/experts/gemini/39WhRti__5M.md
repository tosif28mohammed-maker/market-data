# Intraday Option Selling cum Buying Strategy for Nifty
स्रोत: transcript: Sttrategy Adda · https://www.youtube.com/watch?v=39WhRti__5M · Gemini ने पढ़ा 2026-12-06 17:20 UTC

## Point-by-point
- 9:30 AM par Nifty me 1 lot ATM option sell karein aur 2 lots OTM option buy karein jiska premium ATM premium ke aadhe (<50%) se kam ho.
- Margin requirement per lot setup lagbhag ₹15,000 se ₹16,000 hoti hai (10 lots ke liye ~₹1.5 Lakh).
- Intraday risk management: Capital/margin par 1% ka strict stop-loss rakhein; agar 1% loss dikhe toh turant exit karein.
- Target / Exit: Capital par 1% se 1.5%+ ka profit milte hi book karein, ya max to max 3:00 PM se pehle exit kar dein (3:30 PM tak wait nahi karna).
- Expiry Filter: Expiry wale din (same day expiry) current week contracts me yeh strategy na banayein; agar expiry ke din trade karna hai toh next week ki expiry contracts select karein.

## Niyam
- [new/yes] 9:30 AM intraday me Nifty ka 1 lot ATM option sell karein aur 2 lots OTM option buy karein jiska premium ATM option premium ke aadhe se kam (<50%) ho. | entry: 9:30 AM IST: Sell 1 lot ATM option, Buy 2 lots OTM option (premium < ATM premium / 2) | exit: 1% - 1.5% profit on margin dikhte hi exit karein ya 3:00 PM se pehle position close karein | stop: Capital / Margin par 1% ka loss hote hi position exit karein
- [new/yes] Expiry wale din current week expiry contracts me intraday ratio spread na banayein; expiry day par trade lene ke liye next week weekly expiry contracts ka prayog karein. | entry: Expiry day par 9:30 AM ko NEXT WEEK weekly expiry contracts me entry lein | exit: 3:00 PM se pehle exit karein | stop: 1% loss on total margin
