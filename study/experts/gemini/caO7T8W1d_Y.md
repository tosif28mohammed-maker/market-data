# I built 1,000 trading strategies
स्रोत: transcript: Tosif laptop · https://www.youtube.com/watch?v=caO7T8W1d_Y · Gemini ने पढ़ा 2026-12-16 21:00 UTC

## Point-by-point
- Overfitting ka concept: Agar aap purane data (historical data) par bohot saari strategies test karte hain, toh jo sabse behtareen strategy niklegi, woh sirf luck (kismat) ki wajah se ho sakti hai na ki asli skill ki wajah se.
- Backtest bias: Jitni zyada strategies aap test karenge, utna hi zyada backtest ka result upar ki taraf biased hoga (overfitted hoga), chahe strategy me koi dum na ho.
- Out-of-sample testing: Kisi bhi strategy ko asli taur par parakhne ka tarika yeh hai ki use us data par test kiya jaye jo strategy banate waqt use nahi kiya gaya tha (unseen data / out-of-sample data).
- Multiple testing problem: Agar aap 20 bekaar ideas test karte hain (5% significance level par), toh kam se kam ek ke acha dikhne ki sambhavna 64% hoti hai, aur 100 test karne par yeh 99% ho jati hai.
- Fragile rules se bachein: Agar koi strategy sirf ek hi exact setting par kaam karti hai aur uske aas-paas ki settings fail ho jati hain, toh woh noise ko fit kar rahi hai (overfitting). Asli asar ko thode badlaav bardasht karne chahiye.
- Deflated Sharpe Ratio: Professional quants is math ka istemal karte hain jo yeh dekhta hai ki aapne kitni variations try ki thi, aur us hisab se backtest result ko adjust (haircut) karta hai.

## Niyam
- [known/yes] Own stocks (S&P 500) while the price is above its 200-day moving average and stay out or sit in cash when below. | entry: Price crosses above 200-day moving average | exit: Price drops below 200-day moving average | stop: Number nahi diya
- [new/no] Hold data back: Pick your trading rule on one historical stretch, then validate and judge it strictly on an unseen out-of-sample data stretch. | entry: Number nahi diya | exit: Number nahi diya | stop: Number nahi diya
- [new/no] Count your tries and adjust performance expectations based on the total number of strategy variations tested before finding a winner. | entry: Number nahi diya | exit: Number nahi diya | stop: Number nahi diya
- [new/no] Avoid fragile rules that work on only one exact parameter setting while adjacent parameter settings fail. | entry: Number nahi diya | exit: Number nahi diya | stop: Number nahi diya
