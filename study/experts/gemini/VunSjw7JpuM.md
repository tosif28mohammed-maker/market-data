# Iron Condors: Options Strategy Management
स्रोत: transcript: tastylive · https://www.youtube.com/watch?v=VunSjw7JpuM · Gemini ने पढ़ा 2026-12-15 12:10 UTC

## Point-by-point
- Iron condor setup: Built from two out-of-the-money short vertical spreads (a short put spread below and a short call spread above the current stock price). Both spreads must have the same width.
- Entry credit condition: Collect about one-third (1/3) of the width of the strikes from both spreads combined.
- Profit management: Target 50% of max profit (e.g., if sold for $1.00, buy back at 50 cents; if sold for $1.80, buy back at 90 cents).
- Managing losers (Narrow iron condors, $3 to $5 wide): Treat as defined risk, sit and wait, or at 21 days to go (DTE), roll for a credit if possible. If it requires a debit, sit tight and do nothing. Alternatively, roll the untested side to reduce risk, keeping in mind it shrinks the profit region.
- Managing losers (Wider iron condors, $10, $15, or $20 wide): Behave more like short strangles due to large distance between short and long options. Prudent to roll the untested side when one side is tested to reduce risk and bring in credit without overly shrinking profitability.
- Managing scratches (Neither winner nor loser at 21 DTE): Check Implied Volatility Rank (IVR). If IVR remains elevated as entry, keep the trade on; if IVR has collapsed/decreased, take the trade off to capitalize on volatility mean reversion.

## Niyam
- [new/yes] Set up an iron condor by selling an out-of-the-money short put spread and short call spread of equal width, collecting a total premium of about one-third the width of the strikes. | entry: Sell out-of-the-money short put spread and short call spread of equal width | exit: Manage per profit/loss rules | stop: Defined by long strikes / rolling untested side
- [new/yes] Take off iron condor trades once they reach 50% of max profit. | entry: N/A | exit: Buy back iron condor when value drops to 50% of the initial credit received | stop: N/A
- [new/yes] For narrow iron condors ($3 to $5 wide) when tested, at 21 days to expiration (DTE) roll for a credit if possible; if it costs a debit, sit tight and do nothing. | entry: N/A | exit: Roll for credit at 21 DTE or hold | stop: Defined risk width
- [new/yes] For wide iron condors ($10, $15, or $20 wide) when tested, roll the untested side to reduce risk and collect additional credit. | entry: N/A | exit: Roll untested side spread closer | stop: Defined risk width
- [new/yes] At 21 days to expiration (DTE) if an iron condor is near scratch, keep it on if Implied Volatility Rank (IVR) remains elevated, or take it off if IVR has collapsed. | entry: N/A | exit: Close position if IVR has collapsed; hold if IVR is elevated | stop: N/A
