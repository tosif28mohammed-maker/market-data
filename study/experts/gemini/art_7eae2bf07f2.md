# Stocks with low volatility and momentum for Dec 2026
स्रोत: transcript: freefincal (article) · https://freefincal.com/stocks-with-low-volatility-and-momentum-for-dec-2026/ · Gemini ने पढ़ा 2026-12-20 21:50 UTC

## Point-by-point
- Monthly rebalanced screening methodology combining momentum and low-volatility factors for BSE 100 and BSE 500 universes.
- Safety / Trend Filter: Only stocks trading above the 200-day SMA and satisfying 50-day SMA > 150-day SMA > 200-day SMA pass safety checks to be ranked.
- Composite Percentile Ranking Metrics: Evaluates 1-year CAGR (Rank_CAGR), Ulcer Index measuring downside drawdown duration and depth (Rank_Ulcer), R-squared trend smoothness (Rank_RSQ), and percentage of bullish days via ADX (Rank_ADX).
- Low Volatility Composite Score Formula: 50% * Rank_Ulcer + 30% * Rank_RSQ + 20% * Rank_CAGR.
- Momentum Composite Score Formula: 40% * Rank_CAGR + 30% * Rank_Ulcer + 30% * Rank_ADX.
- Dual Low Volatility + Momentum Composite Score Formula: 40% * Rank_CAGR + 40% * Rank_Ulcer + 20% * Rank_RSQ.
- Fundamental safety check before execution: Verify Return on Equity (ROE), Debt-to-Equity ratio, and Earnings Yield.

## Niyam
- [new/yes] BSE 100 / BSE 500 stocks filter karein jisme Current Price > 200 SMA ho aur 50 SMA > 150 SMA > 200 SMA ho; fir 40% Rank_CAGR + 40% Rank_Ulcer + 20% Rank_RSQ composite score se top stocks select karein monthly rebalance ke saath. | entry: Mahine ke ant/shuruat me top ranked stocks me equal-weight invest karein jo 50 SMA > 150 SMA > 200 SMA aur Price > 200 SMA qualify karein | exit: Agli monthly rebalancing par agar stock safety filter fail kare ya composite ranking se bahar nikal jaye | stop: Safety filter failure (Price < 200 SMA ya 50 SMA breakdown)
- [new/yes] Low Volatility stock selection ke liye 50% Rank_Ulcer + 30% Rank_RSQ + 20% Rank_CAGR score use karein, jisme primary filter lowest Ulcer Index, RSQ close to 1.0, aur lowest standard deviation of log returns ho. | entry: BSE 100/500 universe se lowest Ulcer Index aur highest RSQ wale top qualifying stocks buy karein | exit: Monthly review me Ulcer Index spike hone par ya drawdown badhne par exit | stop: number nahi diya
- [new/yes] Pure Momentum stock selection ke liye 40% Rank_CAGR + 30% Rank_Ulcer + 30% Rank_ADX composite score use karein, sath hi distance from 1-year high minimum aur high positive alpha relative to index ho. | entry: Highest 1-year CAGR, 1-year high ke nazdeek trade karne wale aur high positive benchmark alpha wale top percentile stocks buy karein | exit: Monthly review par momentum rank drop hone par exit | stop: number nahi diya
