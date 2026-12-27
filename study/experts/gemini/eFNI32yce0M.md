# Buy the Ugliest Close? IBS Trading Strategy Backtest on QQQ
स्रोत: transcript: Indicator on Trial · https://www.youtube.com/watch?v=eFNI32yce0M · Gemini ने पढ़ा 2026-12-27 15:30 UTC

## Point-by-point
- Internal Bar Strength (IBS) strategy tests buying daily candles closing in the bottom 9% of their range (IBS < 0.09) while price is above the 220-day simple moving average.
- Position sizing uses half the account on the first buy signal, and adds the second half if another ugly close occurs at a lower price.
- Exit strategy triggers when a candle closes in the top 1.5% of its range (IBS > 0.985) or exactly 14 trading days after the last buy signal.
- The published code checks the previous day's completed candle instead of the current day's candle, introducing a one-day execution delay.
- Testing the exact same strategy on shorter timeframes (5-minute and 15-minute Nasdaq charts) resulted in net losses (-21.8% and -15.4% respectively), while 4-hour charts yielded +46.6%.
- Author description parameters (buy below 0.2, sell above 0.9, 252-day average) differed from the actual script code defaults (buy below 0.09, sell above 0.985, 220-day average).

## Niyam
- [new/yes] Buy QQQ/NDQ/SPY dips using Internal Bar Strength (IBS) below 0.09 when price is above 220-day moving average | entry: Buy half account when daily close is in the bottom 9% of its range (IBS < 0.09) and price > 220-day SMA; add remaining half if a lower ugly close occurs | exit: Exit all when daily close reaches top 1.5% of its range (IBS > 0.985) or 14 trading days elapse after last buy | stop: 14-day time stop or market structure
