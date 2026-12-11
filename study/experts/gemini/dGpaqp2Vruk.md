# 10-Month SMA Timing Model | Backtest Video | S&P 500 (SPY)
स्रोत: transcript: Backtested Strategies · https://www.youtube.com/watch?v=dGpaqp2Vruk · Gemini ने पढ़ा 2026-12-11 06:45 UTC

## Point-by-point
- 10-Month Simple Moving Average (SMA) timing model ko S&P 500 ETF (SPY) par 1994 se 2025 (31 saal) ke data par backtest kiya gaya.
- Har calendar month ke aakhri trading day par SPY ke monthly closes (current month-end close ko shamil karke) se 10-month SMA calculate kiya jata hai.
- Agar current month-end close 10-month SMA ke upar hai to 100% equity se SPY buy/hold kiya jata hai (Market On Close order). Agar close 10-month SMA ke niche hai to exit hokar 100% cash me shift ho jate hain (0% yield modelled). Agar close exactly equal ho to prior position maintain rehti hai.
- Trade execution cost 1 basis point per side (1 bps buy + 1 bps sell) assume ki gayi hai.
- Backtest results (1994-2025): Time in market 78%, trade frequency 0.6 trades/year (~har 1.6 saal me ek trade), win rate 65%. Volatility 12.8% (vs Buy & Hold 18.8%), Max Drawdown -25.5% (vs B&H -55.2%), Sharpe ratio 0.8 (vs B&H 0.6), Calmar ratio 0.4 (vs B&H 0.2), CAGR 9.7% (vs B&H 10.7%).
- Crash protection proof points: Dotcom crash me timing model sirf -11.5% gira (vs B&H -47.5%), Global Financial Crisis me sirf -6.1% gira (vs B&H -55.2%), COVID crash me -12.4% gira (vs B&H -33.7%). 2001 aur 2008 me strategy poore saal 100% cash me rahi.
- Model ki sabse badi kamzori/failure mode whipsaw market hai: 2022-2023 ke sideways/choppy period me model ka apna max drawdown (-25.5%) aaya jabki B&H sirf -18.0% gira tha, kyunki monthly signal galat time par flip hokar late entry/exit karta raha.
- Video me tuned version ka zikr kiya gaya (CAGR 10.3%, Max Drawdown -20.8%, 0.5 trades/yr), par tuned SMA lookback length ka number video me nahi bataya gaya (website par email download ke peeche rakha gaya hai).

## Niyam
- [twist/yes] Har mahine ke aakhri trading day ke close par SPY ka 10-month SMA calculate karein; agar month-end close > 10-month SMA ho to 100% capital se SPY hold/buy karein, aur agar close < 10-month SMA ho to 100% cash me exit ho jayein. | entry: Month-end close bar par Market-on-Close (MOC) buy jab Close > 10-month SMA | exit: Month-end close bar par Market-on-Close (MOC) exit to cash jab Close < 10-month SMA | stop: SMA crossover rule hi trailing stop ka kaam karta hai (no hard price stop)
- [new/no] 10-month SMA jaise monthly trend-following timing model prolonged bear markets (jaise 2000-02 ya 2008) me drawdowns ko 50%+ se ghata kar single digits me laate hain, par range-bound/whipsaw markets (jaise 2022-23) me Buy & Hold se zyada drawdown (-25.5% vs -18%) dete hain. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
