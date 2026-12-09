# I Tested 1 Trading Strategy on 123 Indian ETFs... Here's What Happened
स्रोत: transcript: Finance Dot Com [groq] · https://www.youtube.com/watch?v=B6gxK84ffHg · Gemini ने पढ़ा 2026-12-09 00:15 UTC

## Point-by-point
- Strategy tests 107 Indian ETFs over the last 5 years using 5‑minute candles downloaded from Zerodha.
- Buy signal: any ETF that falls ≥1.5% from its previous‑day close.
- Target profit set at ~5% (sometimes mentioned as 5.5%).
- No stop‑loss is used in the base version of the strategy.
- Liquidity filter: ETF must have a 20‑day moving‑average price above ₹3,00,000 to ensure sufficient trading volume.
- Position sizing: initial capital ₹2 Lakh, allocate only 8% of the portfolio to a single trade, and take at most one trade per day.
- Average holding period observed ≈56 days; total trades executed ≈284 over 5 years.
- Parameter tweaks explored: threshold changed to 1.25% or 5% to broaden the candidate set, and target adjusted accordingly.
- Back‑test results showed 100% winning rate, CAGR ~18‑21%, max drawdown between –6.3% and –15% depending on parameters.
- All code is Python‑based, automating data download, back‑test, and (future) order execution.
- The author stresses the need to debug and verify the 100% win‑rate before trusting the system.

## Niyam
- [new/yes] Buy at market open when the previous‑day close is ≥1.5% lower than its prior close | entry: Market open of the day the condition is met | exit: Sell when price reaches +5% (or +5.5%) from entry price | stop: None (strategy defined without stop‑loss)
- [new/yes] Allocate 8% of total capital to each trade (initial capital ₹2 Lakh) and take at most one ETF trade per day | entry: N/A | exit: N/A | stop: N/A
- [new/yes] Consider only ETFs whose 20‑day moving‑average price exceeds ₹3,00,000 to avoid liquidity issues | entry: N/A | exit: N/A | stop: N/A
