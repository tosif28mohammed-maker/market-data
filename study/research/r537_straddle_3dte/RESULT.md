# r537 (30 Dec 2026 raat deep, AI-6820D9 / FC-5578B9) — Nifty ATM straddle 3 DTE par becho, 1 DTE par kaato (+ ±500 hedge)
Data HF vigneshvi NIFTY WEEK 1-min (2021-2025). Entry expiry se 3 kaarobaari din pehle 9:20, exit 1 DTE 15:15. Kharch 1.5pt/tang. Niyam r537.py me pehle likhe.
| roop | DEV ausat (t) n180 | HOLD ausat (t) n70 | jeet DEV/HOLD | ausat jeet/haar (DEV) |
|---|---|---|---|---|
| A naked | +9.1 (1.17) | +36.4 (2.60) | 64% / 71% | +71 / −103 |
| B ±500 wing (iron fly) | +4.7 (0.75) | +21.7 (2.03) | 66% / 73% | +54 / −88 |
| C naked + stop 1.5x | +8.9 (1.24) | +28.5 (2.10) | 63% / 66% | |
| D fly + stop | +8.6 (1.54) | +24.4 (2.52) | 66% / 71% | +54 / −77 |
| kharch 2x | A +6.1 (0.78), D +2.6 (0.47) | A +33.4, D +18.4 | | |
- DEV me koi roop t>=2 nahi → pehle-likha PASS FAIL.
- Daur-war (A / D, pt/hafta): 2021 +6/+9, 2022 +20/+9, 2023 −5/−2, Jan–Nov 2024 +38/+31 (t2.1/2.7), Nov 2024–Aug 2025 +43/+33, Sep 2025+ (Tuesday expiry) −8/−6 (n15). Kamaai sirf ek 20-mahine ke shaant daur me (asli chaal 0.8% vs credit 1.4%); 2023 bhi shaant tha par ghaata.
- KYON FAIL (fail_why_lib): haar ghatna-daur se khaas nahi judi (andar jeet 66% vs bahar 68%); 5 bade ghaate: Apr-May 2021 COVID doosri lehar, Apr 2022 RBI achanak hike, Apr 2024 Iran drone — tez ek-tarfa chaal ke hafte. Naked me jeet 64% par haar 1.45x jeet.
- Faisla: **बेकार** (DEV t1.2; edge ek daur ka; naya Tuesday-expiry daur manfi). Paper me nahi.
Files: r537.py, r537.out.txt, r537_trades.csv, r537_failwhy.txt
