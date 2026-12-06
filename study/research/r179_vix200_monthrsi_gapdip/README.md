# r179 (6 Dec 2026 21:11 run) — test_queue के 4 नियम
- A VIX<200DMA → crash कम: 20d में -7% गिरावट 6.4% बनाम 11.8% (2021-26: 0.8% बनाम 11.7%); पर crash के 52% दिन VIX<200DMA से शुरू → **अभी analysis में** (risk filter, guarantee नहीं). आज VIX 15.31, 200DMA 15.47.
- B Nifty monthly RSI<40 → longs रोको: 2008 से सिर्फ़ 1 बार (Mar 2020, फिर +20%) → **बेकार**.
- C rally के बाद पहला gap-down ख़रीदो: n13, d5 +0.13 (बाकी gap-downs +0.22) → **बेकार**.
- D monthly RSI 60-65 + month-high break: excess +0.18/+0.38 → **बेकार** (RSI≥70 = पुराना momentum बेहतर).
Scripts: r179.py (index), r179d.py (u500 panel). Outputs *_out.txt.
