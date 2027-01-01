# Is Your Trading Strategy Too Good to Be True? | Overfitting Explained
स्रोत: transcript: Trendshield · https://www.youtube.com/watch?v=5-LE4sTBYr4 · Gemini ने पढ़ा 2027-01-01 20:22 UTC

## Point-by-point
- Model Overfitting: Designing trading rules based on past quirks or known historical crashes causes a strategy to memorize answers rather than learn real market edges, leading to failure in live trading.
- Out-of-Sample Testing: To avoid overfitting, set aside the most recent years of historical data, develop and lock trading rules using only earlier years, and then test the locked strategy on the unseen data period.
- The Nudge Test / Data Perturbation: Test strategy robustness by creating slight variations (nudges) of historical prices (e.g., altering closing prices by a fraction of a percent) and running the rules across multiple copies to check if results remain stable or diverge wildly.

## Niyam
- [new/yes] Out-of-sample data validation: Develop strategy rules on historical data excluding the most recent years, lock the rules, and test them on the unseen recent dataset. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
- [new/yes] Nudge test robustness check: Create minor variations (nudges) in historical price data (e.g., shifting closes by half a percent) and run the trading strategy across all modified copies to evaluate result stability. | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
