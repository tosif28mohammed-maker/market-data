# Averaging Down Trading Strategy (Backtest+Performance)
स्रोत: transcript: Quantified Strategies · https://www.youtube.com/watch?v=NBOGY39woyA · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Strategy 1 (Base Mean Reversion): Enter long when 5-day RSI drops below 35. Exit when price rises above yesterday's highest price.
- Strategy 2 (Averaging Down Strategy): Deploy 50% of capital when 5-day RSI drops below 50. Add remaining 50% capital when daily RSI drops at least 5 points further and remains below 50. Exit using the same trigger (price rises above yesterday's highest price).

## Niyam
- [new/yes] 5-day RSI drops below 35 par entry aur kal ke highest price ke upar nikalne par exit | entry: 5-day RSI < 35 | exit: Price > yesterday's highest price | stop: number nahi diya
- [new/yes] Averaging down entry: 50% capital deploy karein jab 5-day RSI < 50 ho, aur baaki 50% capital tab add karein jab daily RSI kam se kam 5 points aur gir jaye par abhi bhi 50 se neeche ho | entry: Tranche 1: 5-day RSI < 50 (50% capital), Tranche 2: RSI drops additional >= 5 points and still < 50 (remaining 50% capital) | exit: Price > yesterday's highest price | stop: number nahi diya
