# Velocity- and Regime-Aware Detection of Intraday Options Market Manipulation, with Explainable Attribution
स्रोत: book: arx_2608_05373v1_velocity_and_regime_aware_detection_of_intrad.txt · arx_2608_05373v1_velocity_and_regime_aware_detection_of_intrad.txt · Gemini ने पढ़ा 2026-12-12 01:44 UTC

## Point-by-point
- Minute-level pipeline and Delta-velocity feature engineering for options: Resample BANKNIFTY spot and options data at 1-minute frequency. Smooth option Delta with a trailing mean of 15 available observations within each (day, strike, type, expiry) group. Compute Delta-velocity as the difference of 15-period trailing mean Delta divided by elapsed minutes, blanking values when adjacent observations are less than 0.5 or more than 2 minutes apart. Group by day to prevent overnight differences.
- Baseline feature set for options anomaly detection: Use {Option_Price, Implied_Vol, Delta_Velocity} as input features for unsupervised anomaly detection models like autoencoders.
- Time-partitioned model evaluation protocol: Train models on historical data containing no manipulation events, calibrate thresholds on a development period using a recall-first row-quantile grid, and evaluate on a strictly sequestered out-of-sample test period with thresholds fixed in advance.
- Regime-aware market filtering using Hidden Markov Models (HMM): Fit a Gaussian HMM on 4 market-state features (signed return, absolute return, 15-observation rolling volatility, and intraday range) using Bayesian Information Criterion (BIC) to select latent market regimes, and use state posteriors or hard regime assignment for conditional anomaly detection.
- Explainable attribution via SHAP: Compute exact SHAP values over autoencoder reconstruction errors across feature coalitions (e.g., all 2^3 = 8 feature coalitions for 3 features) to decompose and explain every alert into contribution shares from price, volatility, and velocity.

## Niyam
- [new/yes] Banknifty options me 1-minute Delta-velocity feature ka use karke pump-and-crash anomaly detection pipeline banayein | entry: number nahi diya | exit: number nahi diya | stop: number nahi diya
