# r535 (30 Dec 2026 Budhvaar raat deep, i437) — HEDGE_IC noise / majbooti jaanch
Roop: paper HEDGE_IC (1σ short, wing +200, stop IC value >= 3x credit, VIX 11-22, credit<=2.5x median, kharch 4pt, data-bahar wing +10/tang). Data HF vigneshvi NIFTY WEEK 1-min (ATM±10), DEV 2021–Jun24 / HOLD Jul24–2025. Niyam r535.py me pehle likhe.
BASE: DEV +14.0pt/hafta (t3.49, n135) | HOLD +13.9 (t1.42, n53); jeet 75%, ausat jeet +39.6 vs haar −63.1; har saal + (2023 kamzor +188).
| jaanch | nateeja | PASS? |
|---|---|---|
| N1 entry samay 9:20/9:45/10:30/12:00 | DEV t 3.49 / **1.47** / 2.97 / 2.65; HOLD sab + | 3/4 ✓ |
| N2 short strike ±0/50/100 random (200 seed) | DEV ausat 5/50/95 pct +6.6/+11.3/+15.6; t>=2 sirf 78%; HOLD>0 97% | ✗ (80% shart se zara neeche) |
| N3 kharch 4/8/12/16pt | DEV t 3.49/2.49/1.49/0.49; breakeven ~18pt/hafta | ✓ (8pt par t2.5) |
| N4 bhaav noise sd 3pt (stop hilta) | DEV 5pct +14.0 (asar nahi) | ✓ |
| N5 random entry-din placebo | placebo DEV median +4.6 (5-95: +0.7..+9.1), asli +14.0 = 100 pct; entry din +1: DEV +3.6 (t0.98), +2: −0.8 | jaankari — CHETAAVNI |
| N6 block bootstrap (4 hafte) | P(ausat<=0) 0.0008 | ✓ |
- Pehle likhe niyam se: N1/N3/N4 PASS, N2 zara FAIL → 3/4 = 'majboot'.
- **PAR CHETAAVNI (N5 + N1):** kamaai ka bada hissa sirf 'expiry ke agle din 9:20' entry se. 9:45 par DEV aadha (+6.0, t1.5), ek din baad +3.6 (t1.0). Sambhav kaaran: (a) naye weekly ke pehle 5 minute ke bhaav (khulte hi chauda spread, IV ooncha) — asli bazaar me 9:20 par wahi credit milna pakka nahi = data/fill artifact; (b) sach me 'pehle din theta+IV crush' ka fayda. Dono ko alag karna is data (sirf close bhaav, bid/ask nahi) se sambhav nahi.
- Faisla: **अभी analysis में (paper jaari, asli paisa NAHI)**. Paper engine BS-model se expiry-din close par banata hai — asli bhaav wali kamaai ka sabse bada tukda (9:20 khulne ka bhaav) paper me hai hi nahi; isliye paper forward hi asli jaanch. 3 mahine paper ke baad dekho: paper ka ausat r535 ke 9:45/10:30 (+6..+11pt) ke paas ho to theek.
- KYON FAIL (haar wale hafte): r400 jaisa — haar 3.5–6% chaal wale hafton me; jeet 75% par haar 1.6x jeet.
Files: r535.py, r535.out.txt, r535_base_trades.csv
