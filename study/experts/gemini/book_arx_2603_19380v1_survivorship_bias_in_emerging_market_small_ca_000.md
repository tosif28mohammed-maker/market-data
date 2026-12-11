# Survivorship Bias in Emerging Market Small-Cap Indices: Evidence from India's NIFTY Smallcap 250
स्रोत: book: arx_2603_19380v1_survivorship_bias_in_emerging_market_small_ca.txt · arx_2603_19380v1_survivorship_bias_in_emerging_market_small_ca.txt · Gemini ने पढ़ा 2026-12-11 11:51 UTC

## Point-by-point
- Survivor-only backtesting in Indian small-caps overstates annual returns by 4.94 percentage points (26.17% vs 21.23%) and Sharpe ratios by 0.097 points (1.160 vs 1.063).
- Over a 9-year period (2016-2025), the 82.5% removal rate of index constituents comprises 16.1% delisted stocks, 33.1% graduated stocks, and 33.2% demoted stocks.
- Market capitalization proxy calculated via daily traded value (Close Price * Total Traded Quantity) reliably reconstructs historical index composition with 85-90% accuracy.
- Equal-weight portfolio construction with daily rebalancing isolates pure survivorship bias from small-stock failures, whereas value-weighting reveals graduation bias (-2.01pp reversal due to successful large graduates).
- Subperiod analysis confirms survivorship bias is structural and persistent, showing positive bias in 8 out of 10 years and peaking during market stress periods (IL&FS crisis and economic slowdown).

## Niyam
- [new/yes] Reconstruct small-cap historical index constituents using market capitalization proxy based on daily traded value (Close Price * Total Traded Quantity) to rank all NSE-listed equities, excluding the top 150 and selecting the next 250 ranks (151-400) semi-annually at quarter/half-year ends. | entry: Rank stocks by MktCapProxy = Close Price * Total Traded Quantity, select ranks 151 to 400 | exit: Exit or rebalance when stock rank moves outside 151-400 range | stop: number nahi diya
