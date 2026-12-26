# High VIX strategy | fully hedged iron condor | weekly option selling strategy
स्रोत: transcript: Neu Markets · https://www.youtube.com/watch?v=EbhCtlcxpHs · Gemini ने पढ़ा 2026-12-26 19:30 UTC

## Point-by-point
- High VIX environment strategy (VIX above 17 and below 25-26) specifically designed for war-like situations or fear spread where markets are falling.
- Do not deploy this strategy when VIX declines or when VIX rises due to positive upside market momentum.
- Core deployment is done on the day after weekly expiry (e.g., Friday if expiry is Thursday, or Wednesday if Thursday is a holiday) around 11:00 AM after the market settles.
- First level of selling legs: Sell current weekly expiry options at approximately 17 Delta on both call and put sides, matching premiums as closely as possible.
- First level of hedging: Buy options 200 points away from the selling legs in the current weekly expiry to define initial risk.
- Second level of hedging (Optional): Buy 10-rupee premium options in the current weekly expiry on both sides if available by 12:00 PM.
- Third level of hedging (Mandatory): Buy matching premium options in the next weekly expiry corresponding to the option bought in current expiry legs.
- Adjustment rule for downward movement: If the sold put side premium exceeds double its entry price, book the entire downside leg while keeping the upside leg open.
- Adjustment rule for upward movement / major reversal: If the call side premium doubles or a real market reversal occurs (indicated by VIX dropping below 17-18 or news diffusion), square off the entire strategy and redeploy fresh.
- Stop-loss / Risk limit: Maintain a defined max loss threshold around 3.5% of capital using the multi-layered hedging structure.

## Niyam
- [new/yes] Deploy fully hedged triple-layer iron condor in high VIX (17-25) fear/war environment on weekly expiry next day at 11:00 AM, selling 17 delta legs, hedging 200 points away in current expiry, and taking mandatory hedge in next week expiry. | entry: Next day after weekly expiry at 11:00 AM | exit: Book put side if sold put premium doubles; square off entire strategy if call side doubles, VIX drops below 17-18, or real reversal occurs | stop: Max loss limit around 3.5% defined by hedges
