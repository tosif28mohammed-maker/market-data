# r383 — paper OPT_BUY_EXP और FUT_EXP असली भाव पर (23 Dec 2026, i417)
नियम पहले लिखा (r383.py docstring). Data: data/NIFTY.csv (spot ≈ future), HF vigneshvi NIFTY MONTH 1-min (CE proxy).

## A) FUT_EXP (expiry close पर Nifty long → अगला close, ख़र्च 0.02%)
- weekly expiry DEV 2019-02..2024-06: n281, +0.030%/सौदा, t 0.44; बाक़ी दिन +0.052% → मौके से बेहतर नहीं (shuffle p 0.61).
- HOLD 2024-07..2025-12: n79 +0.038% t 0.39; 2026 (paper दौर) n50 +0.094% t 0.67.
- सिर्फ़ महीने की expiry: 2008-2019 n133 +0.371% t 2.95 (पुरानी PASS r209) — पर 2019-24H1 n65 +0.065% t 0.38 (असर घटा); HOLD n18 +0.24%, 2026 n11 +0.49%.
- महीने की न होने वाली weekly expiry: DEV n216 +0.020%, HOLD −0.023%, 2026 −0.016% → कुछ नहीं.

## B) OPT_BUY_EXP (expiry 15:15 ATM CE ख़रीद → अगला दिन 15:15; proxy monthly CE, 1.5pt ख़र्च)
- DEV 2021..2024-06: n139 (ग़ायब 0) औसत −9.6pt (−6.4% premium), जीत 38%, t −1.42. बाक़ी दिन (placebo) +2.5pt.
- HOLD: n60 −1.7pt, जीत 43%.
- Proxy weekly से ज़्यादा दिन वाला option है (theta कम) → असली weekly CE का नतीजा और ख़राब होगा.

## फ़ैसला
- OPT_BUY_EXP: FAIL → paper में नई entry बंद (24 Dec से).
- FUT_EXP weekly: FAIL; महीने की expiry वाला रूप: UNCLEAR (पुराना t 2.95, हाल में कमज़ोर) → paper में सिर्फ़ महीने की expiry पर जारी, forward गिनती.
- Paper बदलाव d06 log में (एक दिन का 1 बदलाव).
