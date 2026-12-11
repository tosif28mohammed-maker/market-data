# We Ran Meb Faber's Rule: Smaller Losses Without Giving Up Return?
स्रोत: transcript: Ground Truth · https://www.youtube.com/watch?v=ktXD2c3GKjQ · Gemini ने पढ़ा 2026-12-11 11:51 UTC

## Point-by-point
- Meb Faber ke Ivy Portfolio Timing Rule ka 13-year out-of-sample test (2013-2025): 5 asset classes (US Equities, International Equities, Bonds, Commodities, Real Estate) me capital 20-20% baant kar har mahine ke aakhri close ko unke 10-month SMA se compare kiya jata hai.
- Agar asset price > 10-month SMA ho toh position hold rakhi jaati hai; agar price < 10-month SMA ho toh position bech kar T-Bills (Treasury Bills / Cash) me switch kar diya jata hai.
- Out-of-sample 13 saal ke testing me timing rule ne Max Drawdown ko -20.66% (buy & hold) se ghata kar -5.63% kar diya, jo ki 15 percentage point ki badi drawdown safety deta hai.
- CAGR return me thodi kami aayi: Timing rule ne 5.05% annual return diya jabki Buy & Hold ne 5.90% annual return diya (0.85% p.a. ka premium reduction long bull runs me ~1/3 capital T-bills me rehne ki wajah se hua).
- Sharpe Ratio (risk-adjusted return) me sudhaar hua: Timing rule ka Sharpe ratio 0.58 raha jabki Buy & Hold ka Sharpe ratio 0.44 tha.
- US Equities (sabse bada return driver) ko hata kar baaki 4 assets par 25-25% weighting ke saath test karne par bhi max drawdown -6.06% vs -20.98% (buy & hold) raha, jo darshata hai ki risk-reduction single-asset distortion nahi tha.
- Backtesting Validation Rule ('Which Years' Question): Published backtest results par bharosa karne se pehle publication ke baad ke out-of-sample years check karein aur hindsight bias se bachne ke liye pass/fail criteria run karne se pehle likhein.

## Niyam
- [twist/yes] Meb Faber's Ivy Portfolio 10-Month SMA Timing Strategy Out-of-Sample Performance Twist: Month-end close > 10-month SMA par 5 asset classes (US Equities, Int Equities, Bonds, Commodities, Real Estate) me 20% asset allocation hold karein aur price < 10-month SMA par T-bills me exit karein. Out-of-sample 13-year results (2013-2025) me isne max drawdown ko -20.66% se ghata kar -5.63% kiya aur Sharpe ratio 0.44 se badha kar 0.58 kiya, halanki CAGR 5.90% se ghata kar 5.05% ho gaya. | entry: Mahine ke aakhri trading day ke close par agar asset price > 10-month SMA ho toh 20% capital allocate/hold karein. | exit: Mahine ke aakhri trading day ke close par agar asset price < 10-month SMA ho toh exit karke Treasury Bills (Cash) me shift ho jayein. | stop: 10-month SMA month-end breach
- [new/no] Pre-registered Out-of-Sample Quantitative Backtest Protocol: Kisi bhi published trading/investment rule ko adopt karne se pehle out-of-sample data par test karein, run se pehle evaluation criteria (drawdown ratio limit, Sharpe ratio threshold, T-bill benchmark) pre-register karein, aur key asset remove karke strategy robustness test karein. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
