# Automate this Swing Strategy in Nifty 50 - Donchian Channel Breakdown & Strategy Rules
स्रोत: transcript: Upsurge Club · https://www.youtube.com/watch?v=ADA7jlItXR8 · Gemini ने पढ़ा 2026-12-08 20:41 UTC

## Point-by-point
- Donchian Channel default setting: 20 period High (upper band), 20 period Low (lower band), and Mid-point. Speaker recommends keeping the default 20-period parameter as it is robust and historical tests show best stability.
- Long-Only Index Structural Edge: Stock market indices like Nifty 50 have a natural upward bias because underperforming stocks are removed and strong growth stocks are added. Hence, long-only strategies on index futures have higher statistical edge compared to shorting.
- Timeframe Selection: Strategy is designed for 60-minute (1-hour) candle charts on Nifty 50 / Index Futures as a swing trading model.
- Execution Rule: Entries and exits must be executed on the OPEN of the NEXT 60-minute candle after a candle closes outside the Donchian channel bands.
- Trailing Stop Delay Edge: Waiting for candle close below 20-period Donchian Low introduces a slight exit delay, but this wider/delayed trailing stop prevents getting stopped out by short-term noise, major gaps, or black swan news events (e.g. Surgical strike, Covid fall, Election gaps).
- Capital Allocation & Margin Risk Buffer: For 1 lot of Nifty Futures (approx ₹2.5 Lakhs margin requirement), keep ₹5 Lakhs total capital to safely absorb maximum historical drawdown (~₹2.77 Lakhs). Keep buffer capital in liquid funds/FD to generate interest until needed for M2M.
- Options Alternative: If trading options instead of futures, use Deep In-The-Money (2-ITM) options to maintain high Delta and mitigate Theta time decay.

## Niyam
- [new/yes] Nifty 50 Futures 60-Minute 20-Period Donchian Channel Long-Only Breakout Strategy: Buy when a 60-min candle closes above 20-period Donchian High, exit when a 60-min candle closes below 20-period Donchian Low. | entry: When a 60-minute candle closes ABOVE the 20-period Donchian Channel Upper Band (highest high of last 20 candles), enter LONG on the OPEN of the immediate next 60-minute candle. | exit: When a 60-minute candle closes BELOW the 20-period Donchian Channel Lower Band (lowest low of last 20 candles), EXIT long position on the OPEN of the immediate next 60-minute candle. | stop: 20-period Donchian Channel Lower Band on 60-minute candle closing basis.
- [new/yes] Futures Strategy Capital Buffer Rule: Maintain 2x initial margin as total capital per lot to absorb maximum drawdown, keeping the excess buffer in liquid yield assets. | entry: number nahi diya (Capital sizing rule before strategy execution) | exit: number nahi diya | stop: number nahi diya
- [new/no] Index Rebalancing Growth Moat Bias: Trade broad market indices primarily on the long side due to self-cleaning index reconstitution and macroeconomic growth bias. | entry: Long side directional bias | exit: number nahi diya | stop: number nahi diya
- [new/yes] ITM Option Replacement Filter for Positional Trend Breakouts: Use 2-ITM Call Options instead of ATM/OTM options when executing trend breakout setups without futures. | entry: When index breakout signal triggers | exit: When index trailing stop signal triggers | stop: Index 20-period Donchian Channel lower band close
