# r273 — Local-AI batch (15 Dec 2026): Hull MA hourly, Supertrend(11,2.9), Quantpedia midday, first-15m candle

Source: office-PC local AI (qwen2.5:7b) reads 14-15 Dec (146 items, 27 'useful'; most generic / level calls / options talk without numbers).
Rules written before results (r273.py docstring). Data: Kaggle 1-min NIFTY50/BANKNIFTY 2015-01 → 2026-05. Cost 2 / 5 pts per round trip; r273b = 1-bar delay + 2x cost.

| rule | Nifty | BankNifty | verdict |
|---|---|---|---|
| A Hull MA(50) on 60-min, long/short on close cross [z2Lydo9p7N4] | 2185 trades +9.5 pts/trade, placebo pctile 100, eras +4.9/+7.6/+17.6; delay+2x cost +5.3 (eras +2.5/+4.1/+10.2), 9/12 yrs + | +14.2 pctile 99; delay+2x +6.5 (2015-18 −2.1) | **अभी analysis में** — placebo से साफ़ ऊपर, पर per-trade पतला (~0.02%), win 32-38%, 2026 YTD −; long-only delay+cost के बाद buy-hold से कम |
| A HMA20 | +3.7 L/S, delay+2x +3.3 (2015-18 −2.4) | +12.1, delay+2x +5.5 (2015-18 −6.4) | analysis (HMA50 के साथ) |
| A HMA9 | −2.0 (= placebo) | −2.8 | बेकार |
| B Supertrend(11,2.9) 60-min L/S [YMiNBYBZhzM] | +26 pts pctile 99; delay+2x +15 pctile 97 but 2023-26 −3.4, last6m −39 | delay+2x pctile 80 | बेकार (हाल के दौर में उल्टा) |
| B Supertrend daily | pctile 74 / long-only 43 | 57 / 34 | बेकार |
| C short 11-12, long 12-14 (Quantpedia S&P) | +0.3 / +0.7 pts gross, t 0.4/0.7, cost से नीचे | t 0.8/1.0 | बेकार (r253 lunch drift भी बेकार) |
| D first 15-min candle direction → 9:30-15:15 | +1.2 gross, 2023-26 −3.6 | −3.9 | बेकार |

Skipped (not testable / known): merger arb (no India deal data), tastylive IC 1/3 width + 50% profit + 21 DTE (options history; r-vrp_condor family), level calls (25,574 / 26,000), RSI<30 buy/70 sell (AI-2CE656 done), 52wH swing (done), FII option candle (no rule).
Forward: Nifty futures HMA50 60-min direction — log weekly in todo; recheck when intraday data refreshed past May 2026.
