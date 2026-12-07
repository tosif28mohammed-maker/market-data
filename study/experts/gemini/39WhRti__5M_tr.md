# Intraday Option Selling Strategy for Consistent Profits: A No-Loss Strategy | Sttrategy Adda
स्रोत: transcript: Sttrategy Adda [groq] · https://www.youtube.com/watch?v=39WhRti__5M · Gemini ने पढ़ा 2026-12-07 03:53 UTC

## Point-by-point
- Strategy is applied intraday on the expiry day of weekly Nifty options (usually Friday).
- Entry is taken around market open (≈9:30 AM) by selling 1 lot ATM Nifty option and simultaneously buying 2 lots at roughly half the sold premium (≈0.5 × premium).
- Net credit per lot is about 1 point (≈₹1‑2).
- Stop‑loss is set at a loss of 1 point on the net position; if hit, exit immediately.
- Profit target is a net gain of ≈1.3 points (or any predefined % of credit) and the position is closed before 3:00 PM (or 3:30 PM) regardless of further upside.
- The market must be inside a predefined “red‑zone” range at entry; as long as price stays within or moves away from this range the trade is expected to be profitable.
- If the market moves sharply up or down, the short‑ATM leg loses value faster than the long‑half‑premium legs, generating profit; sideways movement also yields profit because time decay works in favour of the short leg.
- Position size can be scaled from 1 lot up to 10‑15 lots; margin per lot is ~₹16 k, so 10 lots need ~₹5 lakh of margin.
- The same setup is repeated on the next weekly expiry (e.g., 10 Oct, 17 Oct, etc.) with identical timing and strike selection logic.
- No position is carried beyond the expiry day; any residual loss will materialise only at expiry, so the trade is closed intraday.
- A minimum premium of ~₹70 per lot is preferred to ensure sufficient credit and reasonable risk‑reward.
- Logical premise: a small, repeatable credit with a tight stop‑loss can generate consistent intraday profits without large capital outlay.
- )
- rules
- :
- [{'rule': 'Apply the strategy on the weekly expiry day (Friday) at market open (~9:30\u202fAM) using ATM Nifty options', 'type': 'options', 'market': 'Nifty', 'timeframe': 'intraday (expiry day)', 'entry': 'sell 1\u202flot ATM, buy 2\u202flots at ~0.5\u202f×\u202fpremium', 'exit': 'close all positions by 3:00\u202fPM (or 3:30\u202fPM)', 'stop': 'if net loss reaches 1\u202fpoint, exit immediately', 'conditions': 'market must be inside predefined red‑zone range at entry; premium ≥₹70', 'testable': 'yes', 'data_needed': 'live Nifty price, options chain, premium data', 'new_or_known': 'new', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'intraday', 'verified': 'source me saaf'}, {'rule': 'Sell 1\u202flot ATM Nifty option and buy 2\u202flots at roughly half the sold premium (≈0.5\u202f×\u202fpremium) to create a net credit of ~1\u202fpoint per lot', 'type': 'options', 'market': 'Nifty', 'timeframe': 'intraday', 'entry': 'sell 1\u202flot ATM at premium P, buy 2\u202flots at premium ≈P/2 each', 'exit': '', 'stop': '', 'conditions': 'P\u202f≥\u202f₹70', 'testable': 'yes', 'data_needed': 'options chain with premium values', 'new_or_known': 'new', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'fno', 'verified': 'source me saaf'}, {'rule': 'Set a stop‑loss of 1\u202fpoint on the net position; if loss hits 1\u202fpoint, exit the trade immediately', 'type': 'intraday', 'market': 'Nifty', 'timeframe': 'intraday', 'entry': '', 'exit': 'stop‑loss triggered', 'stop': '1\u202fpoint net loss', 'conditions': '', 'testable': 'yes', 'data_needed': 'real‑time P&L of combined legs', 'new_or_known': 'new', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'intraday', 'verified': 'source me saaf'}, {'rule': 'Take profit when net credit reaches ≈1.3\u202fpoints (or a predefined % of the initial credit) and close before 3:00\u202fPM', 'type': 'intraday', 'market': 'Nifty', 'timeframe': 'intraday', 'entry': '', 'exit': 'net gain\u202f≈\u202f1.3\u202fpoints or % target', 'stop': '', 'conditions': '', 'testable': 'yes', 'data_needed': 'real‑time P&L', 'new_or_known': 'new', 'duplicate_of': '', 'confidence': 'high', 'kind': 'numerical', 'group': 'intraday', 'verified': 'source me saaf'}]

## Niyam
