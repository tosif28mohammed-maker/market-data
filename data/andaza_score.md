# Andaza ka hisaab (robot, 2026-12-31)

Kul andaze 12 | nateeja aa gaya 7 | baaki 5

- Hamara Brier 0.165 (0.25 = sikka uchhalna, kam = behtar)
- Jin 6 andazon ka base rate tha: hamara Brier 0.191 vs sirf base rate 0.180 -> hamari "jod-tod" ne NUKSAAN kiya / koi fark nahi

## Kaha vs hua (calibration)
```
              n  kaha  hua
prob                      
(0.0, 0.3]    1  0.27  0.0
(0.3, 0.45]   2  0.38  0.0
(0.45, 0.55]  2  0.48  0.5
(0.55, 0.7]   1  0.56  0.0
(0.7, 1.0]    1  0.92  1.0
```

## Har andaza
| id | sawaal | kaha | hua | value |
|---|---|---|---|---|
| Q1-2611 | NIFTY close_h > 25819.2 (5d) | 56% | nahi | 25670.00 |
| Q2-2611 | NIFTY ret_h > 2.0 (20d) | 38% | nahi | -1.14 |
| Q3-2611 | BANKNIFTY rel_ret_h > 0.0 (5d) | 50% | haan | 0.71 |
| Q4-2611 | INDIAVIX close_h > 17.7 (5d) | 47% | nahi | 16.10 |
| Q5-2611 | NIFTY min_close_within <= 25044.6 (10d) | 27% | nahi | 25607.20 |
| Q6-2611 | NIFTY absret_h > 2.0 (5d) | 38% | nahi | 0.58 |
| E1-2611 | CMD_GOLD close_h >= 3400.0 (2d) | 92% | haan | 3639.60 |

Niyam: har hafte kam se kam 5 naye andaze (Nifty/BankNifty/VIX/gold/top share) forecasts.csv me; 30+ hone par calibration ka faisla.
