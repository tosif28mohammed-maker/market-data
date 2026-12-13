# Nifty Weekly Rolling Straddle & Ironfly Strategy with Advance Adjustment
स्रोत: transcript: Charting Skills · https://www.youtube.com/watch?v=oohl2mfR2lA · Gemini ने पढ़ा 2026-12-13 11:10 UTC

## Point-by-point
- Execute weekly options strategy on Nifty index expiring on weekly expiry days (specifically Monday/Tuesday implementation as shown).
- Use StockMock platform for automated rolling straddle feature and charting tools.
- Required indicators on 5-minute timeframe: VWAP, 14 EMA, and Straddle chart.
- Entry condition for rolling straddle: Enter when 14 EMA is above VWAP, and the Straddle chart is below both 14 EMA and VWAP on two consecutive 5-minute candle closings.
- Initial setup: Sell At-The-Money (ATM) Call and Put options.
- Rolling rule: Do not roll on every strike change; roll when the spot moves 100 points away from the entry strike (e.g., if ATM was 25950, roll when spot reaches 25850 or 26050) using a 5-minute candle close confirmation.
- Exit / Stop-loss rule for straddle: Exit the strategy immediately if the straddle chart moves above the 14 EMA for two consecutive 5-minute candles (indicating premium expansion/spike). Re-enter only when entry conditions re-appear.
- Overall Target and SL: Book profit or stop-loss at 2% of total margin deployed on the straddle.
- Overnight hedging conversion: Convert the rolling straddle into an Ironfly before market close by buying wings (e.g., buying options ~150-200 points away from the break-even or straddle strike) to limit overnight gap risk.
- Overnight exit/skip rule: If market opens with a gap greater than 1% against the position, exit the strategy immediately; if profits are already above 1% near expiry days like Thursday, book the profit and close the trade.

## Niyam
- [new/yes] Nifty weekly rolling straddle entry based on 14 EMA, VWAP, and straddle chart relationship on 5-minute charts | entry: Sell ATM Call and Put when 14 EMA is above VWAP and Straddle chart is below both on 2 consecutive 5-minute candles | exit: Exit when straddle chart crosses above 14 EMA for 2 consecutive 5-minute candles or at 2% total margin profit/loss | stop: 2% of total straddle margin or straddle crossing 14 EMA on 2 consecutive 5-min candles
- [new/yes] Rolling straddle adjustment strike distance and overnight Ironfly hedging | entry: Roll straddle when spot moves 100 points away from strike; convert to Ironfly by buying wings 150-200 points away before overnight carry | exit: Book profits at 1% to 2% or exit on gaps > 1% | stop: 150-200 point wing distance / 2% margin SL
