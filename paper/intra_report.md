# Intraday paper — hisaab aur seekh

Asli paisa nahi. Stocks kharcha 0.1%, options Rs 60/leg + 0.5 pt. Option bhaav andaza (BS + VIX).

## LIVE (asli din, robot ne us din chalaya): 21 din
```
           trades  win_pct  total_rs  avg_rs  avg_R
strat                                              
GAPBOUNCE      18       50    5080.0  282.22   0.54
GAPFADE         5       40   -1039.0 -207.80  -0.17
TRENDDAY        5       60    1252.0  250.40   0.33
USNIGHT         9       33    1718.0  190.89  -0.17
KUL            37       46    7011.0  189.49   0.24
```
Galtiyon ki ginti:
```
lesson
Nifty ulti disha mein chala                                      7
din bhar kuch nahi hua = setup kamzor                            6
target ke 75% tak gaya phir palta = trailing stop chahiye tha    2
stop 15 min mein = entry jaldi/galat jagah                       2
disha sahi thi par option ka time decay/IV kha gaya              2
```
Discipline niyam ki jaanch (base vs har niyam; jo base se behtar ho wahi rakhenge):
```
                                                 trades  total_rs  win_pct  sabse_bura
niyam                                                                                 
Bina niyam (base)                                    37    7011.0     46.0     -4226.0
D1 din mein 2 haar ya -Rs2,000 -> band (akela)       37    7011.0     46.0     -4226.0
D2 R:R >= 1.5 warna skip (akela)                     31    9884.0     52.0     -4226.0
D3 +1R ke baad stop entry par (akela)                37    5015.0     43.0     -4226.0
D4 Nifty ki disha ke khilaaf entry nahi (akela)      35    7211.0     49.0     -4226.0
D5 din +Rs3,000 -> band (lalach nahi) (akela)        37    7011.0     46.0     -4226.0
SAB niyam ek saath                                   29    8088.0     52.0     -4226.0
```
## REPLAY (pichhle data par wahi niyam — shuruaati andaza): 59 din
```
           trades  win_pct  total_rs   avg_rs  avg_R
strat                                               
GAPBOUNCE      48       50    9911.0   206.48   0.46
GAPFADE        38       55    -688.0   -18.11   0.02
TRENDDAY       15       60    4031.0   268.73   0.35
USNIGHT         9       78   14502.0  1611.33   0.28
KUL           110       55   27756.0   252.33   0.28
```
Galtiyon ki ginti:
```
lesson
din bhar kuch nahi hua = setup kamzor                            22
Nifty ulti disha mein chala                                      13
target ke 75% tak gaya phir palta = trailing stop chahiye tha    10
stop 15 min mein = entry jaldi/galat jagah                        9
```
Discipline niyam ki jaanch (base vs har niyam; jo base se behtar ho wahi rakhenge):
```
                                                 trades  total_rs  win_pct  sabse_bura
niyam                                                                                 
Bina niyam (base)                                   110   27756.0     55.0     -3229.0
D1 din mein 2 haar ya -Rs2,000 -> band (akela)      110   27756.0     55.0     -3229.0
D2 R:R >= 1.5 warna skip (akela)                     72   28132.0     56.0     -3229.0
D3 +1R ke baad stop entry par (akela)               110   24321.0     49.0     -3229.0
D4 Nifty ki disha ke khilaaf entry nahi (akela)      91   26856.0     57.0     -3229.0
D5 din +Rs3,000 -> band (lalach nahi) (akela)       110   27756.0     55.0     -3229.0
SAB niyam ek saath                                   60   21633.0     48.0     -3229.0
```
## Aakhri din 2026-12-17

- GAPBOUNCE RAYMOND 09:30->09:30 STOP: Rs -318 (-1.00R). gap -3.5%, pehle 15 min hara, Nifty gap -0.21%. Seekh: stop 15 min mein = entry jaldi/galat jagah; target ke 75% tak gaya phir palta = trailing stop chahiye tha
