# LEAPS Options Trading Strategies | Nifty Option Selling Strategies | Options Trading Strategies
स्रोत: transcript: IBBM Academy [groq] · https://www.youtube.com/watch?v=ArFhxqA13T8 · Gemini ने पढ़ा 2026-12-09 00:15 UTC

## Point-by-point
- Video explains a positional LEAPS option selling framework for Nifty using RSI 32/52 on 1‑hour candles
- When RSI closes below 32, sell (write) OTM Nifty LEAPS call options; stay in trade until RSI crosses above 52, then exit call and switch to put
- When RSI closes above 52, sell OTM Nifty LEAPS put options; stay until RSI crosses below 32, then exit put and switch to call
- Strike selection must be in multiples of 500‑1000 (e.g., 18,500, 19,000) to ensure liquidity
- Target premium per LEAPS contract is roughly ₹300‑₹400; premium may vary slightly if liquidity is tight
- Each sold LEAPS is hedged with a monthly Nifty option bought at approximately 2 % away from the sold strike (e.g., sell 18,500 call, buy 19,000 monthly call)
- The monthly hedge is rolled over on the monthly expiry date (around the 18th of each month) or one day earlier if the expiry falls on a holiday/weekend
- Position sizing example uses 10 lots; each lot requires roughly one lot‑size margin (current lot size 65)
- All trades are executed on 1‑hour candle closes (e.g., 9:15‑10:15, 10:15‑11:15, etc.)

## Niyam
- [known/yes] Sell Nifty LEAPS call option when 1‑hour RSI closes below 32 | entry: RSI<32 at candle close, sell OTM LEAPS call | exit: RSI crosses above 52, close call position | stop: 
- [known/yes] Sell Nifty LEAPS put option when 1‑hour RSI closes above 52 | entry: RSI>52 at candle close, sell OTM LEAPS put | exit: RSI crosses below 32, close put position | stop: 
- [known/yes] Select LEAPS strike prices in multiples of 500‑1000 (e.g., 18,500, 19,000) to ensure liquidity | entry:  | exit:  | stop: 
- [known/yes] Target premium per LEAPS contract between ₹300 and ₹400 (OTM) | entry:  | exit:  | stop: 
- [known/yes] Hedge each sold LEAPS with a monthly Nifty option bought at approx 2 % distance from the sold strike | entry: Buy monthly option at strike ≈2 % away from sold LEAPS strike | exit: Close hedge when monthly option expires or rolled | stop: 
- [known/yes] Roll over the monthly hedge on the monthly expiry date (around 18th) or one day earlier if expiry falls on weekend/holiday | entry: Close existing monthly hedge on/around 18th, open new monthly hedge for next month | exit:  | stop: 
- [known/yes] Use position size of 10 Nifty lots; each lot requires approx one lot‑size margin (current lot size 65) | entry:  | exit:  | stop: 
- [known/yes] Execute trades on each 1‑hour candle close (e.g., 9:15‑10:15, 10:15‑11:15, etc.) | entry: Check RSI at candle close, act per rules | exit: Switch when opposite RSI level reached | stop: 
