# Is There An Ultimate Trend Following Indicator?
स्रोत: transcript: Alpha Architect · https://www.youtube.com/watch?v=YsZ9F6xGI7c · Gemini ने पढ़ा 2026-12-11 09:20 UTC

## Point-by-point
- 12-month lookback period in time series momentum or trend-following models has historically performed better than 1-month or 3-month lookback periods by capturing behavioral premia and avoiding major drawdowns.
- Absolute momentum strategy compares an asset's 12-month return to cash; go long if the asset beats cash, and switch to cash if cash outperforms the asset.
- Jegadeesh and Titman momentum research shows a strategy selecting stocks based on the previous 12 months' returns and holding for 3 months yields positive monthly excess returns.
- Using an ensemble approach combining time series and moving average rules helps reduce overfitting compared to searching for a single 'perfect' indicator through excessive backtesting.

## Niyam
- [known/yes] 12-month time series momentum signal: Go long if asset 12-month return > cash, otherwise invest in cash. | entry: When 12-month trailing return of the asset is greater than cash return | exit: When 12-month trailing return of the asset is less than cash return | stop: number nahi diya
