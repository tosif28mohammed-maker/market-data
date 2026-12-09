# r196 — GAPFADE (gap-up ≥2% short) exit/stop जाँच (Tosif 9 Dec: "loss ho raha he", jeet/haar 2:1 nahi)
Scripts: r196.py (data/gapday 5-min, 83 दिन Aug-Dec 2026, 415 सौदे, engine जैसा entry 9:20), r196c_h1.py (intraday_hist h1, Nov 2023-Nov 2026, 3599 सौदे, entry 9:15 open), r196b_daily.py (u500 daily 2004-26 — daily open भरोसेमंद नहीं, सिर्फ़ andaza).
Cost 0.12%/सौदा. सब नंबर % प्रति सौदा (₹1 लाख पर ×1000 = ₹).

## 5-min (असली paper जैसा, 9:20 entry)
| रूप | avg % | जीत % | avg जीत / avg हार | replay avg | live avg |
|---|---|---|---|---|---|
| आज का (stop 5m-high+0.5%, 15:15) | 0.37 | 43 | 1.77 | 0.54 | 0.02 |
| **stop entry+2%, 15:15** | **0.50** | **42** | **2.06** | 0.67 | 0.14 |
| stop e+2% + BE after 1R | 0.44 | 33 | 3.03 | 0.61 | 0.08 |
| stop entry+1% | 0.39 | 30 | 3.61 | 0.54 | 0.08 |
| no stop | 0.72 | 57 | 1.27 | 0.84 | 0.48 (worst −11.6%) |
| target 1R / 2R | 0.09 / 0.20 | 56 / 49 | 0.87 / 1.24 | | |
| half@1R + rest BE | 0.23 | 56 | 1.00 | | |
| trail 0.5R | 0.29 | 56 | 1.05 | | |
| time 11:00 / 12:30 | 0.27 / 0.41 | 47 / 46 | 1.48 / 1.70 | | |
सबक: gap-fade पूरे दिन चलता है — target/आधा बेचना/trail **नुकसान**; कमज़ोरी **बहुत तंग stop** (5m high+0.5%) में; entry+2% stop से avg ↑ और ratio ~2.

## 3 साल h1 (entry 9:15 open, stop/close exact)
stop 2%: avg 0.72, जीत 39%, ratio 2.79, 13/13 तिमाही +, H1 0.74 / H2 0.69, last 6m 0.49 (ratio 2.7). stop 1%: 0.80, जीत 32% (बार से नीचे). stop 3%: 0.67/44%/2.0. 10:15 entry (पहला घंटा बाद): सिर्फ़ 0.25 → edge पहले घंटे में; entry देर मत करो.
Liquidity: A 0.52/0.31 (H1/H2), B 1.09/1.16 — B में open print/spread ख़तरा (B ज़्यादा पर भरोसा कम).

## Replay +1.5 लाख बनाम live +3k क्यों
live (29 Oct–8 Dec) में Nifty दिन में ऊपर (open→close +0.32% बनाम replay −0.12%), gap-up वाले शेयर रोज़ 62 (replay 33) = तेज़ी का बाज़ार; Nifty gap-up >0.3% दिनों में live −0.09 (replay +1.54). 3 साल में ऐसी कमज़ोर तिमाहियाँ आती रहीं (2024Q3 0.31, 2026Q3 0.28) — नियम टूटा नहीं, यह normal उतार-चढ़ाव + तंग stop. Dec 2026 (6 दिन) सब रूप − (no-stop छोड़कर).

## फ़ैसला
**काम का (प्रस्ताव, paper only)**: GAPFADE stop = entry+2% (5m-high+0.5% की जगह), कोई target/आधा बेचना नहीं, exit 15:15. बार: जीत 42% (≥40), ratio 2.06, avg +0.50% cost के बाद; 3 साल h1 पर भी पक्का. Engine बदलना daily_strategy run / Tosif OK से.
सीमा: survivorship (आज के symbols), 5m सिर्फ़ 83 दिन, h1 entry open (9:20 नहीं), slippage 0.12% में मान लिया.

## r196e — बाज़ार filter (h1 3 साल, stop 2%, पिछले दिन की जानकारी)
- Nifty gap-up >0.3% दिन: 0.78 / 0.79 (H1/H2) — **बुरा नहीं**, skip filter बेकार (5m live का −0.09 छोटा sample था).
- पिछले दिन Nifty 20DMA के नीचे: 0.96/0.83 बनाम ऊपर 0.62/0.55; 5-दिन Nifty −2% से ज़्यादा गिरा: 1.05/0.94 बनाम +2%+ ऊपर 0.63/0.58. दोनों halves में एक जैसा → तेज़ी के बाज़ार में fade कमज़ोर (पर फिर भी +). Filter से skip नहीं, ज़्यादा-से-ज़्यादा size छोटा (Nifty>20DMA पर) — paper में अलग line से जाँचना.
