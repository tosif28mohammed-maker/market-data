# Buy the Panic, Skip the Euphoria: The Internal Bar Strength Effect Thirteen Years Later (2013–2026)
स्रोत: transcript: Quantpedia (article) · https://quantpedia.com/buy-the-panic-skip-the-euphoria-the-internal-bar-strength-effect-thirteen-years-later-2013-2026/ · Gemini ने पढ़ा 2026-12-21 18:03 UTC

## Point-by-point
- Internal Bar Strength (IBS) is calculated as (Close - Low) / (High - Low), acting essentially as a 1-period Stochastic Oscillator measuring where the close settles within the day's high-low range.
- Long Strategy (Strategy A): Buy at the close when IBS < 0.10 (bottom decile) and hold for 1 day, exiting at the next close.
- Short Strategy (Strategy B): Sell short at the close when IBS > 0.90 (top decile) and hold for 1 day, exiting at the next close.
- Out-of-sample audit across 15 global equity ETFs (QQQ, IWM, EWJ, EWH, FXI, EWU, EWG, EWQ, EWP, EWA, EPI, EWD, EWS, EWI, EWY) from 2013 to 2026 shows that the long strategy survives and delivers low-volatility outperformance, while the short strategy breaks down outside of high-volatility/bear regimes.
- Threshold sweep on the long side (IBS < 0.80) where the portfolio stays invested most of the time and moves to cash only when IBS >= 0.80 outperforms fully invested buy-and-hold by over 300 bps annually with lower drawdown.

## Niyam
- [known/yes] Buy global equity ETFs at the close when Internal Bar Strength (IBS) is less than 0.10 and exit at the next close. | entry: Buy at close when IBS < 0.10 | exit: Exit at next close | stop: number nahi diya
- [known/yes] Go short global equity ETFs at the close when Internal Bar Strength (IBS) is greater than 0.90 and exit at the next close. | entry: Sell short at close when IBS > 0.90 | exit: Exit at next close | stop: number nahi diya
- [new/yes] Core equity overlay strategy: Stay invested in equities and move 100% to cash whenever daily IBS is greater than or equal to 0.80. | entry: Invested in equities continuously | exit: Move to cash when IBS >= 0.80 | stop: number nahi diya
