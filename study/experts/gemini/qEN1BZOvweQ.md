# VWAP Indicator Settings and Backtest Analysis
स्रोत: transcript: Market Gurukul By Varun · https://www.youtube.com/watch?v=qEN1BZOvweQ · Gemini ने पढ़ा 2026-12-17 22:21 UTC

## Point-by-point
- 5-minute timeframe for VWAP crossover generates ~5 signals per day with roughly 50% fake signals (price crossing back within 15 mins).
- 15-minute timeframe for VWAP crossover generates ~3 signals per day with less than 30% fake signals.
- VWAP source setting comparison (HLC/3, Close, OHLC/4) shows negligible difference (less than 1 point, price stays on the same side 99/100 times), default HLC/3 is recommended.
- Anchor VWAP set to 'Session' is superior for intraday; Week and Month anchor VWAPs move too slowly for intraday, producing fewer signals and poorer results.
- VWAP bands used for counter-trend trading (sell at upper band, buy at lower band) failed completely in a 5-year backtest across ~2000 trades (zero winning years out of 6).
- VWAP bands used for breakout entry (candle closing outside band) showed 2 years of good performance but resulted in heavy losses in 2022 (approx 30 points per trade over 5 years).
- Adding a multi-stock filter (taking Nifty VWAP signals only when all 6 major bank stocks are on the same side of their VWAP and band is open) gave 60% win rate in a 2-year test, but failed significantly over 5 years (2022 generated huge losses).
- Intraday stock cash trading (MIS) across all 50 Nifty stocks over 5 years with Rs 20,000 margin per trade resulted in zero profitable stocks due to transaction charges (~Rs 82 per trade against gross earnings of <Rs 10).
- VWAP alone is not a standalone trading strategy; its primary utility is as a directional filter (e.g., take 5 EMA sell signals only below VWAP, buy signals only above VWAP).
- On flat or sideways days (e.g., 14 August 100-point range), 15-minute timeframe naturally cuts down market noise and reduces fake signals compared to 5-minute charts.

## Niyam
- [new/yes] Use 15-minute timeframe instead of 5-minute timeframe for VWAP-based intraday charts to reduce false breakout signals from 50% down to approximately 30%. | entry: Enter on the next candle after a decisive close across the VWAP line | exit: Target at 2x the risk (stop-loss distance) | stop: High or low of the signal candle
- [new/yes] Set VWAP anchor to 'Session' for intraday trading instead of 'Week' or 'Month'. | entry: None | exit: None | stop: None
- [twist/yes] Use VWAP strictly as a directional filter rather than a standalone trigger: take long trades only when price is above VWAP and short trades only when price is below VWAP. | entry: Enter strategy setup (e.g., 5 EMA) only in the direction of VWAP | exit: As per base strategy rules | stop: As per base strategy rules
