# r380 — Intraday Supertrend (14,5)/(20,5) on Nifty/BankNifty (TradingQnA/AnaKiy 22 Dec claim)
Claim: 21 intraday rules all lose on stocks after costs; on indices only Supertrend 14/5 and 20/5 near PF 1.1 (134 days).
Data: Kaggle 1-min 2015-01 -> 2024-06 (DEV only; holdout 2024-07+ NOT opened). Intraday 09:20-15:15, flat at close. Cost 2/5 pts.
| rule | Nifty | BankNifty |
|---|---|---|
| 1-min ST(14,5)/(20,5) | PF 0.93/0.94, t -2.7/-2.1, CAGR -12/-10% | PF 0.90/0.92, CAGR -20/-18% |
| 5-min ST(14,5) | PF 1.10, t 2.0, CAGR 8.0% DD -19% (B&H 12.1% / -38%) | PF 1.02, t 0.5 |
| 5-min ST(14,5) delay 1 bar + 2x cost | PF 1.01, t 0.2, CAGR 0.6% | PF 0.95 |
| 5-min ST(20,5) | PF 1.09 t 1.9; delay+2x t 0.4 | PF 1.04; delay+2x negative |
Verdict: **बेकार** — 1-min clearly loses (their claim of PF~1.1 not reproduced); 5-min Nifty near 1.1 but t<3, below buy-hold CAGR, dies with 1-bar delay. Matches r232/r273/r325: index intraday trend-following has no edge after realistic fills.
Source note: AnaKiy write-up agrees with our own findings (cost is the whole story) — good honest source, low new info.
