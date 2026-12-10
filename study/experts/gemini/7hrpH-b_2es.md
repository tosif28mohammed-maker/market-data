# Backtesting the Williams Percent R trading strategy on the S&P 500
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=7hrpH-b_2es · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Williams %R indicator 0 se -100 ke beech oscillate karta hai, jahan 0 highest high aur -100 lookback period ka lowest low darshata hai.
- Aamtaur par -20 ke upar overbought aur -80 ke niche oversold mana jata hai, lekin short-term mean-reversion ke liye 2-day lookback optimized paya gaya.
- 2-day Williams %R strategy ke niyam: Jab 2-day Williams %R -90 ke niche jaye, tab S&P 500 me long entry li jati hai.
- Exit niyam: Long position se exit tab karein jab 2-day Williams %R -30 ke upar chala jaye YA current day ka closing price pichle din ke high se upar band ho (Close > Yesterday's High).
- Backtest results (1993 se S&P 500 par): 580 trades, 11.5% annual return, market me time exposure sirf 22%, aur maximum drawdown 17% raha (bina slippage aur commission ke).
- Bear markets aur crash periods me behtar perform kiya: 2008 financial crisis me +98.9%, 2020 COVID crash me +43.3%, aur 2022 market fall me +15.7% return diya.

## Niyam
- [new/yes] 2-day Williams %R ke -90 se niche cross hone par long buy karein; jab Williams %R -30 ke upar jaye ya daily close pichle din ke high ke upar ho jaye toh exit karein. | entry: 2-day Williams %R indicator crosses below -90 | exit: 2-day Williams %R crosses above -30 YA current candle ka Close > previous candle ka High | stop: number nahi diya (exit condition par position close hoti hai)
