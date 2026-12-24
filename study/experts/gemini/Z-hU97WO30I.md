# I Re-Built A Quant Trading Strategy With Fable 5
स्रोत: transcript: Lewis Jackson · https://www.youtube.com/watch?v=Z-hU97WO30I · Gemini ने पढ़ा 2026-12-23 23:22 UTC

## Point-by-point
- Hedge funds and quants quantify market states using historical price data instead of subjective indicators like trend lines.
- Market State Classification: Look back over the last 20 days of price history. If price change > +5%, classify as Bull State. If between -5% and +5%, classify as Sideways State. If < -5%, classify as Bear State.
- Markov Property Application: The probability of tomorrow's market state depends entirely on today's current state, not on distant historical price paths.
- State Transition Matrix: Calculate transition probabilities by counting historical occurrences of moving from one state to another across all 9 possible combinations.
- Stickiness Principle: Bull states and bear states are 'sticky', meaning a bull day is statistically most likely to be followed by another bull day, and similarly for bear days.
- Non-Overlapping Window Stickiness Calculation: To calculate stickiness accurately and avoid false high persistence, sample data using non-overlapping 20-day blocks (waiting 20 full bars before looking at the previous 20-day block).
- Signal Generation via State Probabilities: Calculate the net directional signal by subtracting the probability of a bear state from the probability of a bull state for the next day. If positive, go long; if negative, go short.
- Confidence-Weighted Allocation: Scale position size directly based on the net percentage confidence score derived from the transition probabilities (e.g., higher probability spread = larger position/funds allocated).
- Multi-Step Ahead Forecasting: Calculate the likelihood of a state in N days by multiplying the transition matrix probability decimal by itself N times (matrix exponentiation / probability powering).
- Walk-Forward Backtesting Constraint: Prevent look-ahead bias in backtesting by ensuring the algorithmic agent or strategy only references historical data prior to the test point, preventing future data leakage.
- Hidden Markov Method: Combine rule-based state boundaries (like +/- 5%) with an unsupervised Hidden Markov model approach where boundaries and labels emerge purely from observing price history without predefined fixed percentages.

## Niyam
- [new/yes] 20-din ka price return agar +5% se zyada hai toh bull state, -5% se +5% ke beech sideways, aur -5% se kam hone par bear state maanein | entry: Signal positive hone par long entry | exit: State change hone par exit | stop: number nahi diya
- [new/yes] Agਲੇ din ki direction tay karne ke liye bull state ki probability me se bear state ki probability ko subtract karein; agar positive ho toh long aur negative ho toh short karein | entry: Probability difference positive hone par long, negative hone par short | exit: Signal reverse hone par | stop: number nahi diya
