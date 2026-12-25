# I Backtested 'The Only Price Action Strategy You'll Ever Need' on Gold and Bitcoin
स्रोत: transcript: The Shadows Trader - TST · https://www.youtube.com/watch?v=Kisa9eY2WOY · Gemini ने पढ़ा 2026-12-25 19:25 UTC

## Point-by-point
- Test conducted on Gold (1-hour candles, Dukascopy, Jan 2021 to Oct 2026) and Bitcoin (Binance, same period) with a total of 324 trades to backtest a mechanical price action momentum-loss/rejection strategy.
- Swing low/high defined strictly as a candle whose low/high is lower/higher than the 10 candles on both sides, with a price reaction of at least 1.5x Average True Range (ATR) over the next 10 candles.
- ATR calculated using the past 14 periods including gaps; key levels treated as zones from swing candle wick to body.
- Level expiration rules: expires if a candle closes beyond it, once traded, or after 1,500 candles (2-3 months on 1-hour chart).
- Signal conditions: Must occur within 5 candles of the first touch of the zone; only the first touch signal is counted.
- Momentum loss definition: Exactly three consecutive candles immediately preceding the signal where each candle's body size is strictly smaller than the previous one (big, smaller, smallest).
- Rejection candle patterns: Pin bar (wick towards the zone must be at least 2/3 of the candle's total range), Doji (body no larger than 10% of total range), or Engulfing candle.
- Entry: At the open of the candle immediately following the signal setup.
- Stop-loss: Placed 1/10th of an ATR beyond the swing level or the extreme point reached, whichever is further.
- Risk unit (R): Distance from entry to stop-loss. Target set to the nearest live level on the opposite side (minimum distance 1R, default to 2R if no level exists).
- Backtest results showed negative edge: Gold had a 13.6% win rate (14 wins, 89 losses) with a net total of -47R (-0.46R per trade including costs); Bitcoin had an 18.6% win rate (41 wins, 180 losses) with a net total of -92R (-0.42R per trade).
- Max consecutive losses observed: 14 on Gold, 27 on Bitcoin.
- Removing the momentum-loss filter (trading all rejections without shrinking candles) actually reduced losses slightly on both Gold and Bitcoin, proving that visual momentum-loss shrinking candles did not provide a profitable predictive edge.
- Testing alternative variations (e.g., first reversal color candle without shrinking requirement, trading with/against the 20-period daily EMA trend, widening stop-loss to a full 1x ATR) all resulted in negative net expectancy below zero.
- Weekend gaps and spread/trading costs further degrade performance, highlighting the danger of discretionary cherry-picked price action examples versus rigorous mechanical counting.

## Niyam
- [new/yes] Swing point definition filter: A swing low/high requires a candle extreme flanked by 10 candles on each side with a minimum price reaction of 1.5x 14-period ATR within the subsequent 10 candles. | entry: no entry | exit: no exit | stop: no stop
- [new/yes] Key level expiration and zone mapping: Level zone extends from swing candle wick to body; expires if a candle closes beyond it, is traded once, or ages past 1,500 candles. | entry: no entry | exit: no exit | stop: no stop
- [new/yes] Momentum loss sequence entry filter: Require exactly three consecutive candles prior to signal where each candle body is strictly smaller than the previous one. | entry: Next candle open | exit: Nearest opposing level | stop: Level extreme plus 1/10th ATR
- [new/yes] Pin bar rejection validation: The wick towards the key level must comprise at least 2/3 (66.6%) of the total candle range. | entry: Next candle open | exit: Nearest opposing level | stop: Level extreme plus 1/10th ATR
- [new/yes] Doji rejection validation: Doji candle body must not exceed 10% of its total high-to-low range. | entry: Next candle open | exit: Nearest opposing level | stop: Level extreme plus 1/10th ATR
- [new/yes] Stop-loss placement rule: Place stop-loss 1/10th of 14-period ATR beyond the zone level or extreme low/high reached, whichever distance is greater. | entry: Next candle open | exit: Nearest opposing level | stop: Level extreme + 0.1 ATR
- [new/yes] Target assignment rule: Set initial target to the nearest live key level on the opposite side; if distance is less than 1R skip trade, and if no level exists use default 2R target. | entry: Next candle open | exit: Nearest opposing level or 2R default | stop: Level extreme + 0.1 ATR
- [new/yes] Wide Stop-Loss Variation Rule: Expand stop-loss placement to a full 1.0 ATR beyond the key level instead of 0.1 ATR to test reduced stop-out sensitivity. | entry: Next candle open | exit: Nearest opposing level | stop: Level extreme + 1.0 ATR
