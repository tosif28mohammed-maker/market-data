# Champion system v1 — robot result (2026-12-26)

Survivorship: stock list aaj ki hai -> stock configs phoole hue (EW universe me bhi same bias). Holdout = 2024-07 se, khoj me use nahi.

## Walk-forward (har saal pichhle data par best Sharpe config) — asli-jaisa number
- poora 2008-01-31..: {'CAGR': np.float64(16.0), 'maxDD': np.float64(-24.9), 'Sharpe': np.float64(0.71), 'worstYr': np.float64(-25.5)}
- holdout 2024H2-aaj: {'CAGR': np.float64(-5.7), 'maxDD': np.float64(-24.6), 'Sharpe': np.float64(-0.81), 'worstYr': np.float64(-6.6)}
- Sensex same period: {'CAGR': np.float64(9.1), 'maxDD': np.float64(-48.9), 'Sharpe': np.float64(0.24), 'worstYr': np.float64(-51.8)} | holdout: {'CAGR': np.float64(3.6), 'maxDD': np.float64(-15.7), 'Sharpe': np.float64(-0.07), 'worstYr': np.float64(-0.5)}
- EW universe same period: {'CAGR': np.float64(19.0), 'maxDD': np.float64(-57.8), 'Sharpe': np.float64(0.54), 'worstYr': np.float64(-62.4)}
- chune gaye config saal-war: {"2008": "LOWVOL | 20 | none | 0", "2009": "LOWVOL | 20 | sx200 | 0", "2010": "LOWVOL | 20 | sx200 | 0", "2011": "LOWVOL | 20 | sx200 | 0", "2012": "LOWVOL | 20 | sx200 | 0", "2013": "LOWVOL | 20 | sx200 | 0", "2014": "LOWVOL | 30 | sx200 | 0", "2015": "LOWVOL | 30 | sx200 | 0", "2016": "LOWVOL | 30 | ew200 | 0", "2017": "LOWVOL | 30 | sx200 | 0", "2018": "LOWVOL | 30 | sx200 | 0", "2019": "LOWVOL | 30 | ew200 | 0", "2020": "LOWVOL | 30 | ew200 | 0", "2021": "LOWVOL | 30 | ew200 | 0", "2022": "LOWVOL | 30 | ew200 | 0", "2023": "LOWVOL | 30 | ew200 | 0", "2024": "LOWVOL | 30 | ew200 | 0", "2025": "COMBO | 10 | ew200 | 0", "2026": "LOWVOL | 30 | none | 0.3"}

## Top 15 config (2005-2024H1 Sharpe se; holdout alag column)

| config                   |   all_CAGR |   all_maxDD |   all_Sharpe |   all_worstYr |   2005-12_CAGR |   2013-20_CAGR |   2021-24H1_CAGR |   HOLDOUT 2024H2-now_CAGR |   HOLDOUT 2024H2-now_maxDD |
|:-------------------------|-----------:|------------:|-------------:|--------------:|---------------:|---------------:|-----------------:|--------------------------:|---------------------------:|
| Sensex (+1.3% div)       |       15   |       -55.5 |         0.49 |         -51.8 |           15.9 |           13.3 |             17   |                       3.6 |                      -15.7 |
| EW universe (same bias)  |       25.9 |       -67.1 |         0.73 |         -62.4 |           20.2 |           22.3 |             49.5 |                       4.8 |                      -24   |
| Gold INR                 |       12.7 |       -25.4 |         0.44 |         -19   |           21.7 |            5.3 |             10.3 |                      24.8 |                      -28.9 |
| 50/50 Sensex+gold        |       14.9 |       -26.6 |         0.68 |         -17.9 |           20.3 |           10.2 |             14   |                      14.7 |                      -14.7 |
| LOWVOL | 30 | ew200 | 0  |       24.6 |       -16.1 |         1.37 |         -12.5 |           27.6 |           21.5 |             24.6 |                      -0.7 |                      -11.1 |
| LOWVOL | 30 | none | 0.3 |       22.8 |       -20.7 |         1.36 |         -14.2 |           27.5 |           18.1 |             23.5 |                       8.5 |                      -14.7 |
| COMBO | 30 | sx200 | 0   |       29.4 |       -26.2 |         1.35 |         -23.1 |           31.4 |           20.2 |             47.5 |                       6.4 |                       -7.5 |
| COMBO | 10 | ew200 | 0   |       35.9 |       -25.2 |         1.34 |         -22   |           30.9 |           25.3 |             78.1 |                       6   |                      -19.5 |
| COMBO | 30 | ew200 | 0   |       28.8 |       -26.2 |         1.34 |         -23.1 |           28.7 |           21.9 |             46   |                       0.6 |                      -16.3 |
| COMBO | 20 | sx200 | 0   |       30.9 |       -28.9 |         1.32 |         -25.9 |           30.9 |           22.2 |             52.8 |                       7.6 |                       -6.5 |
| COMBO | 20 | ew200 | 0   |       30.1 |       -28.9 |         1.31 |         -25.9 |           28.6 |           22.8 |             52.7 |                       2.5 |                      -15.3 |
| LOWVOL | 20 | ew200 | 0  |       26.2 |       -13.4 |         1.31 |          -8.2 |           30.9 |           22.7 |             23.7 |                       1.5 |                      -11.5 |
| COMBO | 10 | ew200 | 0.3 |       32.3 |       -20.2 |         1.31 |          -9.1 |           34.2 |           21.1 |             57   |                      12.9 |                      -11.6 |
| LOWVOL | 30 | sx200 | 0  |       24.7 |       -16.1 |         1.31 |         -12.5 |           30.7 |           17.8 |             27.8 |                       3.7 |                      -10.8 |
| COMBO | 30 | none | 0.3  |       25.7 |       -34   |         1.31 |         -29.5 |           27.3 |           18.9 |             38.5 |                       9.5 |                      -13.8 |
| LOWVOL | 20 | none | 0.3 |       22.9 |       -17.6 |         1.29 |         -10.4 |           28.9 |           17.1 |             23.2 |                      10.3 |                      -13.3 |
| COMBO | 20 | none | 0.3  |       26.5 |       -38.8 |         1.29 |         -33.2 |           26.2 |           20.3 |             42.6 |                      12.6 |                      -13.5 |
| COMBO | 10 | sx200 | 0   |       34.6 |       -25.2 |         1.28 |         -22   |           31.6 |           23.4 |             73.2 |                       6.6 |                      -10.4 |
| COMBO | 10 | none | 0.3  |       29.3 |       -37.4 |         1.28 |         -30.6 |           26.1 |           21.1 |             59.1 |                      16   |                      -14.6 |
