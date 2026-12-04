# SEBI New Market Timing and F&O Expiry Settlement VWAP Rules
स्रोत: Groww (YouTube) · https://www.youtube.com/watch?v=HudE6HdlGnE · Gemini ने पढ़ा 2026-12-04 11:21 UTC

## Point-by-point
- 7 December 2026 se Stock Market ki closing timings aur F&O expiry settlement rules badal rahe hain.
- Cash market mein normal trading ab 3:30 PM tak chalegi (pehle F&O eligible stocks ke liye 3:15 PM tak thi).
- Closing Auction Session (CAS) duration 20 minute se ghata kar 10 minute (3:30 PM se 3:40 PM) kar di gayi hai.
- CAS Timings: 3:31 PM - 3:36 PM tak Market & Limit orders, 3:36 PM - 3:38 PM tak sirf Limit orders, 3:38 PM - 3:40 PM ke beech Random Close hoga.
- F&O market ki regular trading timing badhakar 3:45 PM tak kar di gayi hai.
- Index Expiry Day Exception: Expiry wale din sirf expiring index contracts 3:30 PM par band honge; non-expiring index contracts aur stock F&O contracts 3:45 PM tak trade hote rahenge.
- F&O Expiry Settlement Mechanism: Expiring contracts ka final settlement CAS closing price ki bajaye cash market ke aakhri 30 minute (3:00 PM se 3:30 PM) ke VWAP (Volume Weighted Average Price) par hoga.
- Official Stock Closing Price: Stock ka official closing price abhi bhi Closing Auction Session (CAS) se hi tay hoga, lekin F&O contracts ka settlement VWAP (3:00-3:30 PM) par alag se hoga.
- Intraday Equity Auto Square-Off: Groww par equity intraday positions ka auto square-off time 3:20 PM rahega.
- CAS mein pending limit aur iceberg orders ke transition rules 8 February 2027 se lagu honge.

## Niyam
- [new/yes] Expiring F&O contracts ka settlement price cash market ke 3:00 PM se 3:30 PM tak ke VWAP (Volume Weighted Average Price) ke aadhar par calculate hoga, na ki Closing Auction price se. | entry: Expiry day settlement calculation window (3:00 PM - 3:30 PM) | exit: Market close | stop: number nahi diya
- [new/yes] Index Expiry Day par expiring index contracts 3:30 PM par close honge, jabki non-expiring index contracts aur stock F&O contracts 3:45 PM tak trade honge. | entry: number nahi diya | exit: Expiring Index: 3:30 PM, Other Index & Stock F&O: 3:45 PM | stop: number nahi diya
- [new/yes] Closing Auction Session (CAS) 3:30 PM se 3:40 PM tak rahega: 3:31-3:36 PM market/limit orders, 3:36-3:38 PM only limit orders, 3:38-3:40 PM random close. | entry: 3:31 PM - 3:36 PM (market & limit orders allowed) | exit: 3:38 PM - 3:40 PM (random close window) | stop: number nahi diya
