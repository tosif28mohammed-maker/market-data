# Is Your Trading Strategy Too Good to Be True? | Overfitting Explained
स्रोत: transcript: Trendshield · https://www.youtube.com/watch?v=5-LE4sTBYr4 · Gemini ने पढ़ा 2027-01-01 22:34 UTC

## Point-by-point
- Model Overfitting: Strategy rules ko purane data (in-sample data) par bar bar tweak karke optimize karne se strategy past data ko yaad kar leti hai, jisse future me loss ho sakta hai.
- Out-of-Sample Testing: Strategy ke rules banane ke liye purane data ka use karein aur kuch saal ka data (out-of-sample) bilkul alag rakh kar lock kar dein; rules lock karne ke baad hi saved period par test karein.
- Nudge Test (Data Perturbation): Historical prices me thoda sa change (jaise close price ko 0.5% upar ya neeche nudge karna) karke check karein ki strategy ke results stable rehte hain ya nahi; agar chhote changes se advantage wipe out ho jaye, toh yeh overfitting ya fragility ka warning sign hai.

## Niyam
- [new/yes] Out-of-sample validation: Develop and lock trading strategy rules on a past period of data, then test them strictly on a separate, unseen recent dataset. | entry: Apply locked rules on unseen data | exit: As per strategy rules | stop: As per strategy rules
- [new/yes] Nudge test stability check: Slightly perturb historical price data (e.g., nudge close prices by +/- 0.5%) across multiple copies to check if strategy results remain stable or diverge wildly. | entry: Run strategy on nudged historical data copies | exit: As per strategy rules | stop: As per strategy rules
