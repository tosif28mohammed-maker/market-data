# Correctness of Backtest Engines (Löw, Maier-Paape, Platen - arXiv:1509.08248v1)
स्रोत: book: arx_1509_08248v1_correctness_of_backtest_engines.txt · arx_1509_08248v1_correctness_of_backtest_engines.txt · Gemini ने पढ़ा 2026-12-08 20:41 UTC

**काम का नहीं:** Yeh ek pure theoretical aur mathematical research paper hai jo trading software backtest engines ki algorithmic correctness aur single-candle order execution ambiguity (intra-period price path uncertainty) ko formally verify karta hai. Isme market me trade karne ke liye koi directional trading strategy, alpha setup, ya entry-exit indicators nahi diye gaye hain.

## Point-by-point
- Candle Data Information Deficiency: OHLC (Open, High, Low, Close) candle data me intra-period exact price path unknown hota hai. Agar ek single candle ki range me entry order level aur protective stop-loss/target dono aa jayein, to candle data se uniquely decide nahi kiya ja sakta ki pehle entry hui ya stop-loss laga.
- Backtest Decision Modes (Ambiguity Resolution): Candle data me non-unique situations ko resolve karne ke liye backtest engine ko teen deterministic modes me se ek use karna zaroori hai: 1) Worst Case (entry ke baad stop-loss hit manna jisse minimum profit/maximum loss ho), 2) Best Case (entry ke baad favorable move manna), ya 3) Ignore (aisi ambiguous trades ko backtest sample se hata dena).
- Model Candles & Transformation Stability: Backtest engine ki correctness verify karne ke liye infinite candles test karne ki zaroorat nahi hoti. Agar backtest engine 'scale/shift invariant' (stable under monotonic transformations) hai, to finite 'model candles' (order levels ke beech 4 sublevels divide karke) par engine test karke complete correctness prove ki ja sakti hai.
- Intra-Period Model Price Series (IPMS): Discrete price path sequences (steps between tick levels) generate karke ek finite sequence size (e.g., n=11) par hi saare possible combinations of execution outcomes (entry price, exit price) cover ho jaate hain.
- Backtest Engine ke 4 Core Assumptions: 1) No intra-period gaps (continuous price flow), 2) Zero slippage liquidity (order requested level par hi fill), 3) Local decision (sirf usi candle ke data par decision, future/past candle ka lookahead bias nahi), 4) Local worst/best case candle close price ke reference par evaluate hona.

## Niyam
- [new/yes] Backtesting me single-candle range ke andar agar Entry aur Stop-Loss/Target dono levels cross ho rahe hon, to backtest engine me strictly 'Worst-Case' mode (entry trigger hone ke baad pehle stop-loss hit) ya 'Ignore' mode chuno taaki overfitted/false performance bias na aaye. | entry: Order trigger level (Stop Buy/Limit Buy) | exit: Worst-case path me Stop Loss price par immediate exit, candle close ka intezar kiye bina | stop: Stop-loss level L1
