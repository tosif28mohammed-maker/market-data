# Weekly Short Iron Condor Strategy | How to Select the Right Strikes
स्रोत: transcript: Learn to F.I.R.E. · https://www.youtube.com/watch?v=52vxodOTcms · Gemini ने पढ़ा 2026-12-26 15:02 UTC

## Point-by-point
- Deploy Weekly Iron Condor on Sensex or Nifty, typically on expiry day for the next week's expiry.
- Select short strikes using approximately 0.2 delta (or slightly less, such as 0.14 to 0.19 delta) for both Call and Put.
- For Sensex option selling, keep a 600-point gap between the selling strike and the respective hedge strike.
- For Nifty option selling, keep a 200-point gap between the selling strike and the respective hedge strike.
- Validate expected credit using the formula: (Gap between strike and hedge) * (Average delta of short options) * (Lot size multiplier). Adjust strikes further out if credit received is significantly higher than calculated expectation to avoid adjustments.
- Exit strategy: Do not hold till expiry; close the Iron Condor 1 or 2 days before expiry once 1.5% to 2.7% return on deployed capital is achieved.
- Position Sizing: Deploy maximum 30% of total capital per week for weekly options, and 30% for monthly options using the same strike selection method.

## Niyam
- [new/yes] Deploy weekly Iron Condor by selling ~0.2 delta Call and Put options and buying hedge options at a fixed distance (600 points for Sensex, 200 points for Nifty) on expiry day for the next week's expiry. | entry: Expiry day for next week's expiry using ~0.2 delta short strikes with 600pt gap (Sensex) or 200pt gap (Nifty). | exit: 1 to 2 days before expiry or when 1.5% to 2.7% return on deployed capital is reached. | stop: No strict numerical stop-loss; exit position when strategy begins to fail or capital risk exceeds planned limits.
- [new/yes] Limit total deployed capital for weekly Iron Condor options selling to a maximum of 30% of total trading capital per week, and another 30% for monthly options. | entry: Allocate max 30% capital for weekly option selling. | exit: Square off position based on strategy rules before expiry. | stop: Capital exposure limit capped at 30% per weekly deployment.
