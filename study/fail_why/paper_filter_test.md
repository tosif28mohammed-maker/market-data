# 5 chetavni filter -> paper kitaabon par? (29 Dec 2026, d06 guardrail jaanch) — FAISLA: koi badlaav nahi

Jaanch: study/fail_why/paper_filter_test.py — RSI2 dip paper (r519 BASE: top-500, close>200 SMA, RSI2<10, agle din open, 6-mahine momentum se top 10,
nikas close>5 SMA ya 10 din, kharch 0.3/0.5%) ka poora portfolio replay saaf (survfree) panel par, filter ke saath aur bina. Filter seema DISC signal dino se.
Saalana % / sabse badi giravat % / saude / jeet % / ausat %:

| Roop | DISC 2003-16 | VAL 2017-24H1 | HOLD 2024H2-aaj |
|---|---|---|---|
| BASE (abhi wala) | 18.2 / -59.7 / 7522 / 59.9 / 0.37 | 18.9 / -23.8 / 2413 / 63.3 / 0.56 | 17.4 / -8.2 / 551 / 64.8 / 0.72 |
| skip top-20% volatility | 11.8 / -52.4 | 16.0 / -23.3 | 13.5 / -9.3 |
| skip top-20% 20 din chaal | 10.2 / -61.1 | 20.7 / -21.3 | 14.1 / -11.8 |
| skip bada gap-down | 16.1 / -51.2 | 18.0 / -25.3 | 15.8 / -8.9 |
| skip volume uchhaal | 13.7 / -68.5 | 17.5 / -23.7 | 10.5 / -8.6 |
| skip mara volume | 11.3 / -51.1 | 21.9 / -19.5 | 10.8 / -10.0 |
| paancho saath | -3.3 / -73.5 | 8.8 / -36.2 | -0.4 / -17.1 |

Nateeja: har filter RSI2 kitaab ko HOLD (aur DISC) me kharab karta hai; is niyam ka fayda isi volatile/gire hue share se aata hai. Guardrail 'OOS me bhi behtar' FAIL -> nahi lagaya.
Playbook momentum (saral roop, fail_why.py PB_MID/PB_SMALL): 5 me se koi filter TIKA nahi (20 din chaal aur volatility HOLD_FAIL). Sirf 'VIX>25 par nayi kharid nahi' dono me TIKA
(edge +0.31 HOLD) — ye 5 me nahi, alag niyam; Playbook 31 Dec se shuru hoga, pehle uska apna replay + forward, phir alag din socho.
Baaki kitaabein (champion, metals52w, combo_mid, ipo_lh, r318, intraday, condor) momentum/options/intraday — in filters ka test nahi hua; koi badlaav nahi.
Sabak: ek 'sab niyamo par ausat' filter kisi khaas niyam par ulta kaam kar sakta hai — har kitaab par apna replay zaroori.
