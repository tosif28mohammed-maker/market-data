# Monthly Options Ratio Spread with Adjustments and Margin Reduction
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=uXZumEt26G0 · Gemini ने पढ़ा 2026-12-15 12:10 UTC

## Point-by-point
- Monthly options ratio spread setup on Nifty: Buy 1 ITM/ATM Call and Sell 2 OTM Calls for a debit, creating a directional hedge with asymmetric payoff.
- Initial setup example demonstrated in the video: Buy one 24,000 Call and sell two 24,400 Calls for June expiry, requiring a net debit of around ₹244-286.
- Margin reduction technique: To reduce high margin requirements on naked/short options, buy far-expiry or weekly/monthly OTM calls of a different expiry to significantly drop required capital (e.g., from ₹3.16L to ₹2.13L or ₹83K).
- Adjustment rule 1 (Profit Booking / Partial Exit): When a decent profit is achieved (e.g., 2% to 3%), square off 50% of the position (one buy lot and two sell lots) to lock in gains and shift the upper break-even point higher.
- Adjustment rule 2 (Risk Mitigation near Expiry): In the final days before expiry, if the market moves near the upper break-even or creates directional risk, buy a closer OTM call (e.g., 24,750 or 24,900) to cap the upside risk completely.
- Adjustment rule 3 (Locking Profit without Loss): Square off the original buy leg and shift long/short strikes closer (e.g., shifting long call to 24,600) to lock a flat risk-free profit regardless of whether the market moves up or down at expiry.

## Niyam
- [new/partly] Nifty Monthly Ratio Spread Setup: Buy 1 ITM/ATM Call and Sell 2 OTM Calls on the current monthly expiry for a net debit to create a defined-downside, undefined-to-controlled-upside strategy. | entry: Buy 1 lower strike Call and Sell 2 higher strike Calls for net debit at the start of the month. | exit: Square off 50% position on reaching 2-3% profit or adjust/lock risk before expiry. | stop: Managed via delta adjustments and buying far OTM/ITM calls to cap upside risk.
- [new/partly] Nifty Options Margin Reduction Setup: Buy far-expiry or alternative-expiry OTM calls against short options positions to reduce initial margin requirement by up to 50-70%. | entry: Buy OTM calls of a different expiry week/month when holding short option positions to lower capital commitment. | exit: Square off the margin-reducing leg when transitioning or rolling over the expiry. | stop: number nahi diya
