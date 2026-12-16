# Intraday paper — hisaab aur seekh

Asli paisa nahi. Stocks kharcha 0.1%, options Rs 60/leg + 0.5 pt. Option bhaav andaza (BS + VIX).

## LIVE (asli din, robot ne us din chalaya): 20 din
```
           trades  win_pct  total_rs  avg_rs  avg_R
strat                                              
GAPBOUNCE      17       53    5398.0  317.53   0.63
GAPFADE         5       40   -1039.0 -207.80  -0.17
TRENDDAY        5       60    1252.0  250.40   0.33
USNIGHT         9       33    1718.0  190.89  -0.17
KUL            36       47    7329.0  203.58   0.28
```
Galtiyon ki ginti:
```
lesson
Nifty ulti disha mein chala                                      7
din bhar kuch nahi hua = setup kamzor                            6
disha sahi thi par option ka time decay/IV kha gaya              2
target ke 75% tak gaya phir palta = trailing stop chahiye tha    1
stop 15 min mein = entry jaldi/galat jagah                       1
```
Discipline niyam ki jaanch (base vs har niyam; jo base se behtar ho wahi rakhenge):
```
                                                 trades  total_rs  win_pct  sabse_bura
niyam                                                                                 
Bina niyam (base)                                    36    7329.0     47.0     -4226.0
D1 din mein 2 haar ya -Rs2,000 -> band (akela)       36    7329.0     47.0     -4226.0
D2 R:R >= 1.5 warna skip (akela)                     30   10202.0     53.0     -4226.0
D3 +1R ke baad stop entry par (akela)                36    5333.0     44.0     -4226.0
D4 Nifty ki disha ke khilaaf entry nahi (akela)      34    7529.0     50.0     -4226.0
D5 din +Rs3,000 -> band (lalach nahi) (akela)        36    7329.0     47.0     -4226.0
SAB niyam ek saath                                   28    8406.0     54.0     -4226.0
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
## Aakhri din 2026-12-16

- GAPBOUNCE UJJIVANSFB 09:30->15:10 TIME: Rs +734 (+0.78R). gap -5.3%, pehle 15 min hara, Nifty gap -0.57%. Seekh: Nifty ulti disha mein chala
- USNIGHT NIFTY 25800CE 22Dec 10:20->15:10 TIME: Rs -4,226 (-0.32R). S&P raat -1.3% -> 10:15 ke baad Nifty sambhalta (f54). 
