# r519 — TA asli tareeke se (entry + nikas + portfolio + Nifty-mausam), saaf data

Configs: 120 (bahu-jaanch: itne me 1-2 tukke se bhi achhe dikh sakte hain). Kharch 0.3/0.5%.

## Benchmark
```
             DEV_cagr  DEV_dd  VAL_cagr  VAL_dd  HOLD_cagr  HOLD_dd
entry                                                              
BENCH_EW100       8.5   -69.7      11.1   -56.7       10.5    -22.2
BENCH_EW500      11.4   -75.5      13.0   -61.5       14.2    -24.7
BENCH_NIFTY       NaN     NaN       NaN     NaN        NaN      NaN
```

## PASS (2 / 104)
```
entry exit     gate univ  trades  win  avgwin  avgloss  DEV_cagr  VAL_cagr  HOLD_cagr  DEV_dd  HOLD_dd verdict
 RSI2   MR     NONE U500 17180.0 61.1    3.43    -4.36      19.8      41.7       35.8   -66.1    -29.5    PASS
 RSI2   MR NIFTY200 U500 10477.0 61.4    3.27    -4.10      14.7      28.0       20.7   -38.5    -23.1    PASS
```

## Placebo (RANDOM entry, wahi nikas/gate) — sirf nikas+gate se kitna
```
 entry  exit     gate univ  trades  win  avgwin  avgloss  DEV_cagr  VAL_cagr  HOLD_cagr  DEV_dd  HOLD_dd
RANDOM    MR     NONE U500 23323.0 52.0    3.13    -3.52      -9.9     -12.9      -14.9   -82.6    -56.8
RANDOM FIX20     NONE U500  2850.0 50.7   11.15    -8.94       7.4      13.4       11.4   -76.0    -27.9
RANDOM   ATR     NONE U500  2843.0 30.8   18.62    -8.37     -15.0       0.2        4.4   -93.0    -50.3
RANDOM SMA50     NONE U500  4583.0 35.3   12.62    -5.53       4.5       7.7       12.6   -87.5    -37.6
RANDOM    MR NIFTY200 U500 13618.0 51.1    2.91    -3.18       1.0     -19.2       -9.8   -58.8    -41.2
RANDOM FIX20 NIFTY200 U500  1781.0 49.5   10.31    -8.26       5.2       1.9        7.4   -43.5    -35.0
RANDOM   ATR NIFTY200 U500  1670.0 33.5   16.20    -7.33       0.8      -1.9        3.8   -68.2    -43.1
RANDOM SMA50 NIFTY200 U500  1945.0 32.0   16.68    -5.33      11.2       7.9        2.5   -39.5    -37.9
RANDOM    MR     NONE U100 25186.0 56.3    2.66    -2.99      29.6       4.3        0.3   -59.0    -49.6
RANDOM FIX20     NONE U100  2851.0 50.9    9.91    -8.74       2.9       2.3        9.3   -75.6    -30.3
RANDOM   ATR     NONE U100  3095.0 30.7   13.93    -7.15     -20.1       1.5       -6.7   -94.9    -50.5
RANDOM SMA50     NONE U100  6840.0 37.9    6.95    -4.46     -14.8       2.2      -10.6   -93.3    -51.9
RANDOM    MR NIFTY200 U100 14571.0 55.5    2.35    -2.74       6.3       1.8        0.2   -34.2    -32.5
RANDOM FIX20 NIFTY200 U100  1782.0 50.5    8.90    -7.52       2.1       6.9        6.3   -51.9    -39.1
RANDOM   ATR NIFTY200 U100  1886.0 32.4   11.68    -6.04      -5.3       2.5       -8.9   -68.9    -47.5
RANDOM SMA50 NIFTY200 U100  2458.0 32.5    9.55    -4.17      -1.8       8.0       -3.1   -53.6    -44.8
```

## Sab (DEV+VAL CAGR se kram)
```
   entry  exit     gate univ  trades  win  avgwin  avgloss  DEV_cagr  VAL_cagr  HOLD_cagr  DEV_dd  HOLD_dd             verdict
    RSI2    MR     NONE U500 17180.0 61.1    3.43    -4.36      19.8      41.7       35.8   -66.1    -29.5                PASS
   NR7BO SMA50     NONE U500  2082.0 29.6   27.33    -6.90      16.2      34.7        8.5   -59.1    -40.2 FAIL (HOLD me gira)
   NR7BO SMA50 NIFTY200 U500  1153.0 31.8   26.56    -6.58      14.4      29.7       -1.8   -35.6    -36.1 FAIL (HOLD me gira)
   BO252 SMA50     NONE U500  1233.0 39.6   28.59   -10.70      20.7      22.2        2.9   -46.7    -41.5 FAIL (HOLD me gira)
    RSI2    MR NIFTY200 U500 10477.0 61.4    3.27    -4.10      14.7      28.0       20.7   -38.5    -23.1                PASS
   NR7BO FIX20     NONE U500  2826.0 50.8   12.41    -9.35      13.9      26.3        8.0   -75.6    -43.9 FAIL (HOLD me gira)
   BO252 SMA50 NIFTY200 U500   826.0 41.0   25.90    -9.79      14.4      22.4        6.0   -31.1    -32.6 FAIL (HOLD me gira)
   NR7BO FIX20 NIFTY200 U500  1740.0 51.4   11.12    -8.08      14.3      19.6       -0.3   -28.0    -36.1 FAIL (HOLD me gira)
  RANDOM    MR     NONE U100 25186.0 56.3    2.66    -2.99      29.6       4.3        0.3   -59.0    -49.6             placebo
ENGULF50 SMA50     NONE U500  2591.0 27.1   17.53    -4.20      18.0      14.0        0.4   -47.4    -40.0 FAIL (HOLD me gira)
    RSI2    MR     NONE U100 10658.0 64.0    2.83    -3.84      25.2       6.8       13.5   -36.4    -25.3                FAIL
    BO55 SMA50 NIFTY200 U500   855.0 40.5   25.92   -10.25      13.1      18.7        2.0   -35.5    -34.4 FAIL (HOLD me gira)
    RSI2 FIX20     NONE U500  2822.0 52.9   12.08   -10.08      14.9      15.9       14.0   -76.4    -32.5 FAIL (HOLD me gira)
   HHHL5 SMA50     NONE U500  1941.0 32.6   22.41    -6.84      23.1       5.4       -0.8   -50.5    -43.4                FAIL
   BO252 FIX20     NONE U500  2582.0 49.4   13.19    -9.44      21.7       6.5        9.5   -46.3    -39.6                FAIL
   VOLBO SMA50     NONE U500  1379.0 35.3   26.75   -10.13      13.8      11.3        1.7   -64.4    -48.0                FAIL
    BO55 SMA50     NONE U500  1368.0 36.8   28.48   -11.19      19.2       3.8       -0.4   -64.0    -44.4                FAIL
  RANDOM FIX20     NONE U500  2850.0 50.7   11.15    -8.94       7.4      13.4       11.4   -76.0    -27.9             placebo
  GCROSS SMA50     NONE U500  1745.0 32.4   18.49    -5.82      13.9       5.9        5.6   -46.0    -22.0                FAIL
  RANDOM SMA50 NIFTY200 U500  1945.0 32.0   16.68    -5.33      11.2       7.9        2.5   -39.5    -37.9             placebo
   NR7BO   ATR NIFTY200 U500  1620.0 31.7   17.99    -6.83       4.9      13.3       -8.8   -50.2    -50.4                FAIL
   VOLBO SMA50     NONE U100   913.0 38.7   20.93    -8.53       6.6      11.3        8.8   -41.5    -27.3                FAIL
   NR7BO   ATR     NONE U500  2561.0 31.0   20.05    -7.62      -1.6      19.4       -4.7   -81.2    -59.6                FAIL
ENGULF50 SMA50 NIFTY200 U500  1646.0 24.8   16.65    -3.92       9.5       8.2       -5.3   -28.0    -41.8                FAIL
   VOLBO SMA50 NIFTY200 U500   887.0 37.2   23.11    -9.54       7.7       9.9        1.6   -29.3    -29.1                FAIL
    BO55 SMA50     NONE U100  1272.0 36.9   17.53    -7.81       5.1      12.4       -1.7   -44.0    -37.0                FAIL
    RSI2 FIX20     NONE U100  2634.0 51.5    9.70    -8.42       7.6       8.4       -0.3   -54.5    -41.7                FAIL
   BO252 SMA50     NONE U100  1083.0 38.4   17.05    -7.73       4.6      11.1        1.6   -44.1    -34.4                FAIL
   BO252 FIX20 NIFTY200 U500  1704.0 50.8   11.09    -8.83       7.8       7.8        7.0   -37.8    -32.9                FAIL
    RSI2    MR NIFTY200 U100  6691.0 63.4    2.57    -3.50      10.5       4.9       12.3   -22.8    -28.8                FAIL
    BO55 FIX20     NONE U500  2727.0 50.3   12.44    -9.89      14.9       0.1       12.6   -64.6    -30.9                FAIL
ENGULF50 FIX20     NONE U500  2602.0 51.2    9.80    -8.17       6.0       8.0        8.3   -64.7    -37.3                FAIL
   HHHL5 SMA50     NONE U100  1788.0 32.8   14.27    -5.38       5.3       8.2       -0.2   -53.2    -29.2                FAIL
    PB20 FIX20     NONE U100  1497.0 53.0    8.62    -7.84      -0.7      14.0        1.3   -37.3    -28.2                FAIL
    BO55 FIX20     NONE U100  2407.0 51.1    8.92    -7.74       4.6       8.3        4.3   -43.1    -28.1                FAIL
  RANDOM SMA50     NONE U500  4583.0 35.3   12.62    -5.53       4.5       7.7       12.6   -87.5    -37.6             placebo
    BO55 FIX20 NIFTY200 U100  1604.0 50.0    8.40    -6.83       4.6       7.3        1.1   -30.2    -20.8                FAIL
   HHHL5 SMA50 NIFTY200 U500  1084.0 33.3   19.26    -7.24       7.5       4.2        1.5   -29.7    -37.1                FAIL
  GCROSS SMA50     NONE U100   877.0 35.9   15.26    -5.22       7.9       3.8        5.4   -23.7    -10.6                FAIL
    BO55 FIX20 NIFTY200 U500  1738.0 49.0   11.13    -8.65       7.7       3.7        4.0   -38.5    -33.9                FAIL
   NR7BO SMA50     NONE U100  2039.0 29.4   16.43    -5.51       4.6       6.4       -4.8   -56.3    -40.3                FAIL
   HHHL5 FIX20     NONE U100  2150.0 51.6    8.97    -8.02       3.8       7.0        2.2   -59.5    -30.3                FAIL
   VOLBO SMA50 NIFTY200 U100   597.0 37.9   19.37    -8.17       0.9       9.7        9.9   -37.3    -24.8                FAIL
  GCROSS SMA50 NIFTY200 U500  1109.0 31.3   18.58    -5.81       8.7       1.6       -0.2   -31.4    -30.4                FAIL
    BO55 SMA50 NIFTY200 U100   852.0 35.4   17.70    -7.37       4.1       6.1       -0.3   -26.3    -34.0                FAIL
   BO252 FIX20     NONE U100  2066.0 50.2    8.85    -7.60       4.5       5.3       -0.2   -47.3    -27.9                FAIL
   BO252 SMA50 NIFTY200 U100   770.0 37.7   15.60    -7.43       1.1       8.4        2.5   -30.4    -32.0                FAIL
ENGULF50 SMA50     NONE U100  1673.0 26.3   13.54    -3.49       5.9       3.6        2.5   -38.4    -17.7                FAIL
  RANDOM FIX20 NIFTY200 U100  1782.0 50.5    8.90    -7.52       2.1       6.9        6.3   -51.9    -39.1             placebo
  GCROSS SMA50 NIFTY200 U100   593.0 34.1   16.63    -5.36       4.5       4.3        4.2   -22.8    -11.4                FAIL
   VOLBO FIX20     NONE U100  1381.0 50.8   10.09    -8.88      -0.7       9.2        4.6   -42.8    -22.8                FAIL
   HHHL5 SMA50 NIFTY200 U100  1015.0 34.2   14.22    -5.34       4.6       3.9        2.7   -26.8    -25.2                FAIL
    PB20 FIX20 NIFTY200 U100   949.0 51.1    7.64    -7.05      -0.3       8.5       -1.9   -37.6    -23.9                FAIL
   VOLBO FIX20 NIFTY200 U100   866.0 50.7    9.11    -7.92      -1.5       9.7        4.1   -41.7    -22.8                FAIL
  RANDOM    MR NIFTY200 U100 14571.0 55.5    2.35    -2.74       6.3       1.8        0.2   -34.2    -32.5             placebo
ENGULF50   ATR NIFTY200 U500  1427.0 33.8   13.31    -5.73       4.8       3.2       -2.6   -33.3    -27.2                FAIL
    PB20   ATR     NONE U100  1549.0 34.0   11.88    -5.74      -5.6      13.3       -3.4   -54.9    -33.3                FAIL
   BO252 FIX20 NIFTY200 U100  1465.0 48.9    8.07    -6.82       0.2       6.9        2.2   -32.9    -20.0                FAIL
  RANDOM FIX20 NIFTY200 U500  1781.0 49.5   10.31    -8.26       5.2       1.9        7.4   -43.5    -35.0             placebo
ENGULF50 FIX20     NONE U100  1643.0 52.3    8.05    -7.56       2.2       4.6        1.3   -51.8    -18.6                FAIL
```
