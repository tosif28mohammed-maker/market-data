# High Return Options Strategy | 6 Months Backtest with Zero Adjustment
स्रोत: transcript: Profit Breakout · https://www.youtube.com/watch?v=uj-m0qakn60 · Gemini ने पढ़ा 2026-12-20 15:58 UTC

## Point-by-point
- Weekly options deployment: Buy 1 lot of Call and 1 lot of Put at 50 Delta, and buy 1 lot of Call and 1 lot of Put at 10 Delta in weekly expiry.
- Monthly options deployment: Sell 2 lots of Call and 2 lots of Put at 50 Delta in monthly expiry.
- Adjustment/Exit rule: Exit all positions and wait for volatility to normalize if India VIX reaches or exceeds 23.

## Niyam
- [new/yes] Weekly + Monthly Delta Hedged Option Strategy: Buy weekly 50 delta CE/PE (1 lot each) and 10 delta CE/PE (1 lot each), and sell monthly 50 delta CE/PE (2 lots each), exit all if India VIX >= 23 | entry: Deploy weekly 50 delta and 10 delta long options along with monthly 50 delta short options (2 lots each) | exit: Exit all positions when India VIX reaches or exceeds 23, or square off weekly options before expiry and roll over | stop: Exit entire strategy if India VIX >= 23
