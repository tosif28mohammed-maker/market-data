# 4 Bond Trading Strategies (Backtested)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=pgZaqAC7_ks · Gemini ने पढ़ा 2026-12-29 18:16 UTC

## Point-by-point
- US Treasury 20-year bond ETF (TLT) par 20 saal ka backtest karke 4 bond trading strategies batayi gayi hain jismein slippage aur commission 0.03% rakha gaya hai.
- Strategy 1 (Long End of Month Seasonal Strategy): TLT ko mahine ke 4th last trading day par buy karein aur mahine ke last trading day ki close par sell karein.
- Strategy 2 (Short Start of Month Seasonal Strategy): TLT ko mahine ke aakhri din short karein aur naye mahine ke 7th last trading day ki close par cover karein. Isme ex-dividend adjustment ka dhyan rakhein.
- Strategy 3 (Combined Long and Short Seasonal Strategy): Mahine ke 4th last trading day par TLT buy karein, mahine ke ant mein sell karke short position reverse karein, aur naye mahine ke 7th trading day par short position cover karein.

## Niyam
- [new/yes] Buy TLT on the fourth last trading day of the month and sell at the close on the last trading day of the month. | entry: Fourth last trading day of the month | exit: Close of the last trading day of the month | stop: number nahi diya
- [new/yes] Short TLT at the end of the month and cover the position at the close of the seventh last trading day of the month, adjusting for ex-dividend. | entry: End of the month (last trading day) | exit: Close of the seventh last trading day of the new month | stop: number nahi diya
- [new/yes] Buy TLT on the fourth last trading day of the month, sell and reverse to short at month end, and cover the short position on the seventh trading day of the new month. | entry: Fourth last trading day of the month for long; Month-end close for short reverse | exit: Month-end close for long; Seventh trading day of the new month for short cover | stop: number nahi diya
