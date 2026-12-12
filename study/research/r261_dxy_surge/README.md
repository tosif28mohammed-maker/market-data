# r261 — Dollar surge (DXY 60d ≥ +5%) → India vs EM (i307), 12 Dec 2026
Rule (पहले लिखा, r261.py docstring): event = DXY 60 कारोबारी दिन में ≥+5% पहली बार, 120 दिन cooldown, 1990+ (34 events; आज वाला 27 Nov 2026).
Result: Sensex USD 120d +11.8% बनाम आम +6.9% (p0.29); Sensex−KOSPI 120d +2.3 बनाम +2.6 (p0.92); SensexUSD−EEM +1.4 बनाम +2.4 (p0.64).
India-vs-EM पर dollar-surge का कोई भरोसेमंद असर नहीं → FAIL. Sector tilt (u1000 top-500, 20 events): कोई भी sector ≥75% बार एक दिशा + chance-band के बाहर नहीं (Construction Materials n5 छोड़कर).
Side finding (r261b): dollar surge के बाद gold 120d +9.8 बनाम +5.3 (p0.03, hit 68% vs 50%), दोनों दौर +; पर 4%/6% threshold पर p≈0.10-0.12 → UNCLEAR; उल्टा (DXY ≤−5%) पर कोई असर नहीं. Silver 5%: +13.4 बनाम +5.7 (p0.05), 4/6% पर नहीं.
Scenarios: India पहले से KOSPI से ≥10pp आगे (n5, अभी 38.5pp): SX−KOSPI 120d +11.2 पर SXUSD−EEM −11.2 (उल्टे संकेत, n छोटा). Sensex 200DMA नीचे (n16) → USD 120d +31 (2009/2020 crash bounce). DXY आगे भी चढ़ा (hindsight) → SensexUSD 60d +1.2 vs पलटा +11.0.
Files: r261.py, r261_out.txt, r261_events.csv, r261b.py, r261b_out.txt
