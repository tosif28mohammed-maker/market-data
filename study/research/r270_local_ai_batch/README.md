# r270 — Local-AI batch (14 Dec 2026): Connors R3, Raschke ROC2+3/10 osc, Hanna VIX+thrust

Source: office-PC local AI (qwen2.5:7b) reads 13-14 Dec (160 items, 28 'useful'; most generic / no numbers / already tested).
Rules written before results — see r270.py docstring. Output: r270_out.txt. Data NIFTY/BANKNIFTY/INDIAVIX 2008-26.

| rule | Nifty | BankNifty | verdict |
|---|---|---|---|
| R3 (RSI2 3-day fall, <10, >200DMA, exit RSI2>70) | n77 +0.40%, placebo pctile 88, 2021-26 net(0.25) -0.01 | n68 +0.32, pctile 56 | बेकार (RSI2 family, nothing beyond r260/r262) |
| RAS (ROC2 + 3/10 osc rising 3 days, >EMA20) | n12 +0.98, pctile 94 | n10 +1.29, pctile 86 | बेकार (too few trades) |
| HAN (VIX 14-22 & +2% day / 10d +5%) 10d/20d | +0.89 / +1.34, pctile 79 / 74 | +0.38 / +1.37, pctile 13 / 37 | बेकार |

Other items skipped: PDH/15-min scalping (ZONE_BO r200/r202 covers), multibagger screen PE<20/ICR>=10/sales>=10% (fund_tester family, fundamentals 4y only),
turn-of-month (r209), 200DMA-cross lists, option level calls (no rule), wheel/IC generic.
