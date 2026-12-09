# r200 — Dhan intraday नियम, Kaggle 1-min 2015 – May 2026
## A) DHAN-10 BankNifty 1-min 200EMA pullback + candle confirmation (3743 सौदे)
Trend (EMA200 30 bar में ऊपर/नीचे, 10 bar EMA के एक तरफ़) → EMA छूना → 3 bar में confirm (पिछले bar high के ऊपर close) → entry; stop pullback low; cost 3 pts.
target 1R/2R/3R: −0.11/−0.10/−0.10 R (जीत 50/34/27%), 15:15 तक: +0.02R (t 0.4); 4 में 3 दौर मंफ़ी. → **बेकार**.
(random-bar placebo और भी बुरा −0.2..−0.5R — 1-min BankNifty में trend-side random entry पर ही नुकसान; नियम उससे बेहतर पर 0 से नीचे.)
## B) DHAN-06 Nifty 5-min zones (upper = R1+PDH, lower = S1+PDL)
| रूप | n | avg points (cost 2 के बाद) | जीत % | avg जीत/हार | t | दौर 15-18/19-21/22-24/25-26 |
|---|---|---|---|---|---|---|
| **zone breakout, stop zone के दूसरे सिरे, 15:15 exit** | 2035 | **+5.5** | 38 | 2.01 | 3.1 | +3.7 / +3.3 / +7.5 / +11.8 |
| zone breakout, target 2R | 2035 | +0.04R | 44 | 1.35 | 1.4 | 19-21 ~0 |
| zone rejection (वापस range में) 2R / 15:15 | 1576 | −0.07R / 0.00R | 40/34 | | | बेकार |
| सिर्फ़ PDH/PDL breakout | 2452 | +1.2 | 32 | 2.2 | 0.8 | |
| सिर्फ़ R1/S1 breakout | 2236 | +3.7 | 25 | 3.6 | 2.5 | जीत बार से नीचे |
Narrow zone breakout ख़राब (−0.03R), mid/wide +0.07..0.09R (2R exit). Long और short दोनों +.
Random-time placebo पर भरोसा नहीं (दिशा बाद के breakout से = lookahead), इसलिए तुलना 0 से.
1 lot (65) पर ~₹360/सौदा, ~185 सौदे/साल.
## फ़ैसला
- DHAN-10: **बेकार**. Rejection: **बेकार**.
- DHAN-06 zone breakout + 15:15 exit (target नहीं): **अभी analysis में** — 11 साल, चारों दौर +, जीत 38% (≥35), ratio 2.0, पर छोटा (+0.14R). ORB (r198, ~0) से बेहतर. अगला: paper forward line (ORB की जगह?), Nifty futures basis/slippage असली.

## r200d — दूसरे index पर (cost 0.01%, 15:15 exit)
| index | zone breakout avg % / R / जीत / t | Camarilla H4/L4 |
|---|---|---|
| Nifty | 0.040 / 0.20 / 38% / 3.1 (4/4 दौर +) | 0.062 / 0.20 / 45% / 3.2 (4/4) |
| BankNifty | 0.052 / 0.20 / 36% / 2.8 (4/4) | 0.078 / 0.17 / 43% / 2.9 (2025-26 −0.05) |
| FinNifty | 0.073 / 0.20 / 38% / 4.1 (4/4) | 0.056 / 0.18 / 42% / 2.4 (2025-26 −0.02) |
→ zone breakout तीनों index, चारों दौर + = **analysis-मज़बूत** (छोटा edge ~0.2R; जीत 36-38% बार के किनारे).

## r200e — coin-flip control (वही समय, वही stop दूरी, दिशा random / उल्टी)
नियम +5.5 pts (t 3.1, जीत 38%) | उल्टी दिशा −0.8 (t −0.4) | coin +1.3 (t 0.7) → breakout की दिशा में असली जानकारी (~4-6 pts/सौदा), सिर्फ़ stop/hold ढाँचे का असर नहीं.

## r200f — out-of-sample (Kaggle के बाद): data/intraday 5-min 4 Sep – 9 Dec 2026 (scripts/zone_bo_watch.py)
Nifty n41: avg +0.056%/सौदा (backtest +0.040), जीत 46%, avg R +0.23 | BankNifty n39: +0.125%, जीत 44%, R +0.64. दोनों +, backtest जैसे या बेहतर (3 महीने, ज़्यादातर तेज़ी का दौर — long ज़्यादा).
