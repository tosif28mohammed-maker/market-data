# If You Only Watch One AI Trading Video Make It This (Ex Market Maker)
स्रोत: transcript: Chart Fanatics · https://www.youtube.com/watch?v=tjwA25Hi2qs · Gemini ने पढ़ा 2026-12-21 21:48 UTC

## Point-by-point
- Former European bank institutional market maker Matteo Conti demonstrates coding, backtesting, and automating quantitative trading strategies using ChatGPT and MultiCharts (PowerLanguage).
- Strategy is based on academic paper 'Market Intraday Momentum' which posits that the first 30 minutes of equity index trading define institutional supply/demand imbalances that dictate directional drive for the remainder of the session.
- Instrument used: Nasdaq 100 Futures (NQ) on a 5-minute timeframe.
- Opening Range: High and Low of the first 30 minutes of trading (8:30 AM to 9:00 AM Central Time / 9:30 AM to 10:00 AM Eastern Time).
- Entry rule: Open a long position when the first 5-minute candle closes strictly above the 30-minute opening range high.
- Trade Frequency Filter: Maximum 1 trade per day.
- Directional Bias: Long-only strategy outperforms long+short strategy on equity index futures because market positive beta and buyer imbalance persistence make short trades lower expectancy and drag down profit factor (dropping profit factor from 1.23 to 1.13 and average trade from $150 to $93).
- Stop Loss: Placed at the low of the 30-minute opening range (8:30 - 9:00 AM Central Time).
- Take Profit: Defined by Reward-to-Risk ratio input (optimized at 0.75 R:R for prop firm evaluations, or 1.0 - 1.25 R:R for raw profit maximization).
- Time Exit: Close position at 14:30 Central Time (3:30 PM Eastern Time) to eliminate overnight gap/drift risk and comply with day-trading/prop firm rules.
- Viability Filter: NQ futures strategy average trade must be greater than $80 before costs to safely cover round-trip commission (~$5) and slippage (~$5).
- Prop Firm Geometry Rule: Risk-to-reward ratio < 1.0 (e.g. 0.75) combined with high win rate (>60%) maximizes the statistical probability of passing prop firm challenges compared to high R:R setups.

## Niyam
- [twist/yes] NQ 5-minute 30-min Opening Range Breakout (Long Only): Enter long on Nasdaq 100 Futures when 5-min candle closes above 8:30-9:00 AM Central Time range high, stop loss at range low, target 0.75 R:R, exit at 14:30 Central Time. | entry: 8:30 AM se 9:00 AM Central Time (30 min) ke high ke upar pehli 5-minute candle close hone par long entry lein. Din me sirf 1 trade. | exit: Take profit target = 0.75 * Risk (ya 1.0 * Risk), ya fir shaam 14:30 Central Time (3:30 PM ET) par compulsory time exit. | stop: 8:30 AM se 9:00 AM Central Time range ka lowest price point (range low).
- [new/yes] Equity Index Futures me Long-only ORB momentum setups short leg ki tulna me zyada profitable hote hain kyunki index ka positive beta aur buyers imbalance lambe samay tak bana rehta hai. | entry: Equity index futures par ORB strategies banate waqt sirf long setups par dhyan dein, short side skip karein. | exit: Strategy specific rules | stop: Strategy specific rules
- [new/yes] NQ Futures intraday algorithmic strategy tabhi live deployment ke liye viable hai jab uska average trade (expected value per trade) minimum $80 ho (commission $5 aur slippage $5 cover karne ke liye). | entry: Backtest metric filter: Average trade > $80 before costs. | exit: N/A | stop: N/A
- [new/no] Prop Firm evaluation challenges ko pass karne ki probability maximize karne ke liye strategy ki geometry me Reward-to-Risk ratio < 1.0 (jaise 0.75) aur win rate > 60% select karein. | entry: Strategy optimization me high win rate (60%+) aur lower R:R (0.75:1) setup ko prefer karein. | exit: Target 0.75 R:R | stop: 1 R risk
