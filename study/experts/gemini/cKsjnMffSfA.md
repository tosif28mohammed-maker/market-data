# Detailed Analysis of Theta Decay in Nifty | With Backtested Strategy & Research
स्रोत: transcript: joshiQuant · https://www.youtube.com/watch?v=cKsjnMffSfA · Gemini ने पढ़ा 2026-12-24 04:23 UTC

## Point-by-point
- Theta decay research shows maximum time-value decay happens closer to expiry, specifically between 1 DTE and 0 DTE.
- Backtested selling an At-The-Money (ATM) straddle (selling 1 ATM Call and 1 ATM Put with same strike) at various Days To Expiry (DTE) and squaring off at 0 DTE or 1 DTE.
- Testing different holding periods revealed that initiating the straddle at 3 DTE and exiting at 1 DTE generates superior returns (~Rs 5 lakh) with lower drawdowns compared to holding until 0 DTE.
- Position size used in the test was 65 quantity (1 lot of Nifty).
- No stop-loss was used in the strategy; risk management was handled strictly via position size and portfolio combination/hedging.
- Hedging the overnight risk of naked option selling by buying far-out-of-the-money options (closest to Rs 5 premium) of the next weekly expiry helps control Value at Risk (VaR) without adding significant margin friction.

## Niyam
- [new/yes] Sell an ATM Straddle (1 ATM Call and 1 ATM Put of the same strike) on Nifty at 3 DTE and exit the position at 1 DTE. | entry: Sell ATM Call and ATM Put at 3 DTE | exit: Square off/exit positions at 1 DTE | stop: number nahi diya
