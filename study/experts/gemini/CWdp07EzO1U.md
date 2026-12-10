# Bi-weekly Short Strangle with Calendar Wing Hedging (Tweaked Iron Condor Setup)
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=CWdp07EzO1U · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Bi-weekly options strategy initiated on the first day of a fresh expiry (e.g., 6th May) targeting a 10-14 days distant expiry (e.g., 19th May expiry).
- Sell an OTM Put (e.g., 23,900 Put of 19th May) and buy an immediate lower strike Put for downside safety (e.g., 23,800 Put of 19th May).
- Sell an OTM Call (e.g., 24,500 Call of 19th May) to collect credit.
- Instead of buying the OTM Call hedge for the same 19th May expiry (which increases debit), buy a Call option of a nearer weekly expiry (e.g., 12th May expiry 24,700 Call) to reduce upfront cost and enhance credit collection.
- Target 2% to 2.5% return per bi-weekly trade (translating to >5% monthly).
- Management/Adjustment Rule: On or before the expiry of the nearer weekly hedge leg (e.g., 11th May end of day before 12th May expiry), square off the near-expiry hedge leg to avoid sudden margin/fund requirement changes.
- Convert the position into a standard Iron Condor by purchasing the required OTM Call hedge in the main expiry (e.g., 19th May 24,700 Call or adjusted lower to lock risk).
- Profit Booking Rule: Book profits when 2% to 3.5% return on allocated capital is achieved within 5-7 days, or lock in profits by squaring off partial lots (e.g., 50% quantity) once target returns are reached.

## Niyam
- [new/yes] Bi-weekly tweaked iron condor using near-expiry calendar wing for credit enhancement | entry: Sell OTM Put (e.g., 100 pts below), Buy immediate lower Put in same expiry; Sell OTM Call in target expiry, and Buy OTM Call hedge in the near/upcoming weekly expiry | exit: Book profit at 2% to 3.5% return or square off on/before the near-expiry hedge expiration | stop: Managed via structural adjustments or defined max loss limits (e.g., keeping risk under 1-2% of allocated capital)
