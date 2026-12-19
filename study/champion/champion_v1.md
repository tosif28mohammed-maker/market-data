# Champion system v1 — robot result (2026-12-19)

Survivorship: stock list aaj ki hai -> stock configs phoole hue (EW universe me bhi same bias). Holdout = 2024-07 se, khoj me use nahi.

## Walk-forward (har saal pichhle data par best Sharpe config) — asli-jaisa number
- poora 2008-01-31..: {'CAGR': np.float64(16.0), 'maxDD': np.float64(-24.9), 'Sharpe': np.float64(0.71), 'worstYr': np.float64(-25.5)}
- holdout 2024H2-aaj: {'CAGR': np.float64(-6.5), 'maxDD': np.float64(-24.6), 'Sharpe': np.float64(-0.87), 'worstYr': np.float64(-7.5)}
- Sensex same period: {'CAGR': np.float64(9.2), 'maxDD': np.float64(-48.9), 'Sharpe': np.float64(0.24), 'worstYr': np.float64(-51.8)} | holdout: {'CAGR': np.float64(4.1), 'maxDD': np.float64(-15.7), 'Sharpe': np.float64(-0.05), 'worstYr': np.float64(-0.5)}
- EW universe same period: {'CAGR': np.float64(19.0), 'maxDD': np.float64(-57.9), 'Sharpe': np.float64(0.54), 'worstYr': np.float64(-62.5)}
- chune gaye config saal-war: {"2008": "LOWVOL | 20 | none | 0", "2009": "LOWVOL | 20 | sx200 | 0", "2010": "LOWVOL | 20 | sx200 | 0", "2011": "LOWVOL | 20 | sx200 | 0", "2012": "LOWVOL | 20 | sx200 | 0", "2013": "LOWVOL | 20 | sx200 | 0", "2014": "LOWVOL | 30 | sx200 | 0", "2015": "LOWVOL | 30 | sx200 | 0", "2016": "LOWVOL | 30 | ew200 | 0", "2017": "LOWVOL | 30 | sx200 | 0", "2018": "LOWVOL | 30 | sx200 | 0", "2019": "LOWVOL | 30 | ew200 | 0", "2020": "LOWVOL | 30 | ew200 | 0", "2021": "LOWVOL | 30 | ew200 | 0", "2022": "LOWVOL | 30 | ew200 | 0", "2023": "LOWVOL | 30 | ew200 | 0", "2024": "LOWVOL | 30 | ew200 | 0", "2025": "COMBO | 10 | ew200 | 0", "2026": "LOWVOL | 30 | none | 0.3"}

## Top 15 config (2005-2024H1 Sharpe se; holdout alag column)

| config                   |   all_CAGR |   all_maxDD |   all_Sharpe |   all_worstYr |   2005-12_CAGR |   2013-20_CAGR |   2021-24H1_CAGR |   HOLDOUT 2024H2-now_CAGR |   HOLDOUT 2024H2-now_maxDD |
|:-------------------------|-----------:|------------:|-------------:|--------------:|---------------:|---------------:|-----------------:|--------------------------:|---------------------------:|
| Sensex (+1.3% div)       |       15   |       -55.5 |         0.49 |         -51.8 |           15.9 |           13.3 |             17   |                       4.1 |                      -15.7 |
| EW universe (same bias)  |       25.8 |       -67.2 |         0.73 |         -62.5 |           20.1 |           22.3 |             49.5 |                       4.2 |                      -24   |
| Gold INR                 |       12.7 |       -25.4 |         0.44 |         -19   |           21.7 |            5.3 |             10.3 |                      24.7 |                      -30.3 |
| 50/50 Sensex+gold        |       14.9 |       -26.6 |         0.68 |         -17.9 |           20.3 |           10.2 |             14   |                      15   |                      -14.7 |
| LOWVOL | 30 | ew200 | 0  |       24.5 |       -16.1 |         1.37 |         -12.5 |           27.6 |           21.6 |             24.4 |                      -0.7 |                      -11.1 |
| COMBO | 30 | sx200 | 0   |       29.5 |       -26.2 |         1.36 |         -23.1 |           31.5 |           20.4 |             47.6 |                       5   |                       -7.6 |
| LOWVOL | 30 | none | 0.3 |       22.7 |       -20.7 |         1.35 |         -14.2 |           27.5 |           17.9 |             23.3 |                       8.1 |                      -14.7 |
| COMBO | 30 | ew200 | 0   |       28.9 |       -26.2 |         1.35 |         -23.1 |           28.8 |           22.1 |             46.2 |                      -0.7 |                      -16   |
| COMBO | 10 | ew200 | 0   |       35.8 |       -25.2 |         1.34 |         -22   |           31.1 |           24.8 |             78.2 |                       4.5 |                      -19.5 |
| COMBO | 20 | sx200 | 0   |       30.8 |       -28.9 |         1.32 |         -25.9 |           31   |           21.9 |             53.1 |                       5.8 |                       -6.5 |
| COMBO | 20 | ew200 | 0   |       30.1 |       -28.9 |         1.32 |         -25.9 |           28.7 |           22.6 |             53   |                       0.7 |                      -15.9 |
| COMBO | 30 | none | 0.3  |       25.8 |       -34   |         1.32 |         -29.5 |           27.5 |           19   |             38.6 |                       8.1 |                      -13.5 |
| COMBO | 10 | ew200 | 0.3 |       32.3 |       -20.2 |         1.31 |          -9.3 |           34.3 |           20.8 |             57.1 |                      11   |                      -13.7 |
| LOWVOL | 30 | sx200 | 0  |       24.7 |       -16.1 |         1.31 |         -12.5 |           30.7 |           17.9 |             27.5 |                       3.8 |                      -10.8 |
| COMBO | 10 | sx200 | 0   |       34.9 |       -25.2 |         1.3  |         -22   |           32.2 |           23.3 |             73.3 |                       5.2 |                      -10.4 |
| LOWVOL | 20 | ew200 | 0  |       26.2 |       -13.4 |         1.3  |          -8.2 |           30.9 |           22.8 |             23.7 |                       1.3 |                      -11.5 |
| COMBO | 10 | none | 0.3  |       29.5 |       -37.4 |         1.29 |         -30.6 |           26.6 |           21   |             59.2 |                      14.2 |                      -14.6 |
| LOWVOL | 20 | none | 0.3 |       22.9 |       -17.6 |         1.29 |         -10.4 |           28.9 |           17   |             23.2 |                       9.8 |                      -13.3 |
| COMBO | 20 | none | 0.3  |       26.5 |       -39.6 |         1.29 |         -33.9 |           26.3 |           20.1 |             42.8 |                      10.7 |                      -13.5 |
