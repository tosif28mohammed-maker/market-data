# I Re-Created A Quant Trading Strategy With Claude Code (Insanely Cool)
स्रोत: transcript: Lewis Jackson · https://www.youtube.com/watch?v=ZVMTeDBmSrI · Gemini ने पढ़ा 2026-12-10 10:57 UTC

## Point-by-point
- Market State Definition: Bull state = last 20 days return >= +5%; Bear state = last 20 days return <= -5%; Sideways = anything in between.
- Markov Property: The probability of tomorrow's state depends solely on today's state, ignoring historical path.
- Transition Matrix: A 3x3 grid calculating the probability of moving from State A (today) to State B (tomorrow) based on historical frequency of transitions.
- Stickiness/Persistence: The diagonal of the 3x3 matrix (Bull-to-Bull, Bear-to-Bear, Sideways-to-Sideways) represents the probability of the current state continuing.
- Matrix Squaring: To forecast states N-days into the future, raise the transition matrix to the power of N.
- Signal Generation: Calculate (Probability of Bull tomorrow - Probability of Bear tomorrow). A positive result indicates a long bias, negative indicates a short bias. The magnitude of the result determines position sizing.
- Hidden Markov Model (HMM): An unsupervised learning method that identifies market regimes (Bull/Bear/Sideways) by observing price patterns without pre-defined subjective labels.
- Walk-Forward Backtesting: A method to prevent look-ahead bias by recalculating the transition matrix daily using only data available up to that specific day.

## Niyam
- [new/yes] Define market state based on 20-day rolling return: >=5% Bull, <=-5% Bear, else Sideways. | entry: N/A | exit: N/A | stop: N/A
- [new/yes] Calculate transition matrix probabilities and trade based on (Bull_Prob - Bear_Prob) differential. | entry: Long if (Bull_Prob - Bear_Prob) > 0; Short if < 0 | exit: When signal flips or probability differential decreases | stop: Not specified
