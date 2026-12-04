# Option Chain OI Imbalance Strategy (Pre‑Opening Center Strike)
स्रोत: transcript: Anant Ladha [groq] · https://www.youtube.com/watch?v=5Jw78NCTIPE · Gemini ने पढ़ा 2026-12-04 21:35 UTC

## Point-by-point
- Pre‑opening price (≈9:08 AM) is taken as the centre strike for the day’s option‑chain analysis.
- Number of strikes to monitor equals the days remaining to expiry (e.g., 5 days → ATM ± 5 strikes).
- Only the ATM strike and the selected range are examined; all other columns are ignored.
- Compare open interest (OI) of the ATM call vs ATM put: higher OI side is considered the “weight” side and the opposite side is taken as the trade direction.
- Aggregate OI across the selected strikes (ATM ± D); net higher OI on calls signals a likely downside move, net higher OI on puts signals upside.
- The “Change in OI” column (day‑over‑day) is used as confirmation – a negative change on the weight side strengthens the opposite‑side signal.
- Out‑of‑the‑money strikes beyond the selected range are ignored because their premiums are too low to be meaningful.
- The centre strike (pre‑opening level) is fixed for the whole session; it is not shifted after market open.
- The trader watches the option chain continuously from 5:30 AM to 3:30 PM and exits when the OI imbalance reverses or the session ends.

## Niyam
- [new/yes] Use the pre‑opening price (≈9:08 AM) as the centre strike for the day’s option‑chain analysis | entry:  | exit:  | stop: 
- [new/yes] Select strikes = ATM ± D where D = days to expiry (including same‑day expiry) | entry:  | exit:  | stop: 
- [new/yes] If ATM call OI > ATM put OI, expect downside; take short Nifty or buy puts. If ATM put OI > ATM call OI, expect upside; take long Nifty or buy calls | entry: when OI imbalance observed at ATM | exit: market close or when OI reverses | stop: not specified (number not given)
- [new/yes] Aggregate OI across selected strikes (ATM ± D); if net OI higher on calls, trade opposite side (short Nifty/buy puts); if net OI higher on puts, trade opposite side (long Nifty/buy calls) | entry: when net OI imbalance observed across selected strikes | exit: market close or when net OI flips | stop: not specified (number not given)
- [new/yes] Use the ‘Change in OI’ column as confirmation: a negative change on the side with higher OI strengthens the opposite‑side trade signal | entry:  | exit:  | stop: 
- [new/yes] Ignore out‑of‑the‑money strikes beyond the selected ATM ± D range because their premiums are too low to affect price movement | entry:  | exit:  | stop: 
- [new/yes] Monitor the option chain continuously from 5:30 AM to 3:30 PM; exit the position when the OI imbalance reverses or at session end | entry:  | exit: when imbalance reverses or at market close | stop: 
