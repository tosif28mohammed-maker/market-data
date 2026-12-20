# PLAYBOOK — Tosif ka paisa banane ka niyam-patra (20 Dec 2026, sirf saabit niyam; asli paisa Tosif ki haan ke baad hi)

Maqsad: roz saaf jawab — kya kharido, kab, kab becho, kitna, ya cash. Har niyam saaf data (delisted sahit), kharch aur holdout se guzra hai.
Robot: scripts/playbook_paper.py (paper, roz), scripts/decision.py ('aaj kya hai' me Playbook + Khabar section).

## 1. Mukhya hissa: mahine ka momentum (paper book 'PLAYBOOK', 31 Dec 2026 ke signal se)
- KAB: har mahine ka aakhri kaarobaari din signal; agle din 3:00-3:25 PM close ke paas LIMIT.
- KYA: do hisse, har ek me 15 share, barabar paisa.
  - MID (turnover rank 101-500): score = momentum 12-1 + kam utaar-chadhav + residual momentum.
  - SMALL (rank 501-1000): wahi score, par apne group ke neeche 20% delivery% wale share BAHAR (r341: aise share ~0.6-0.9%/mahina peeche).
- KAB BECHO: sirf mahine ke rebalance par, jab share rank 30 se bahar ho jaye. Beech me koi target nahi.
- KITNA: har share = hisse ka 1/15. Asli paisa aaye to: kul ka zyada se zyada ~60-70% isme, baaki cash/gold.
- SABUT: 2017-24 (kharch+tax) MID ~27%/saal, girawat -33%; SMALL ~28%/saal, girawat -47%; NIFTYBEES 17%/-38%. COMBO se farq t<2 = umeedwar, pakka nahi.
- JOKHIM: bure saal me 30-50% girawat mumkin. Isliye paper pehle, phir chhoti rakam.

## 2. Roz ke shares (decision.py) — chetavni niyam
- Small-cap me kam delivery% = -1 score (r341). Is mahine ka 'bura mausam' = -1 (f81/r337c). Kamzor fundamentals, kamzor industry = minus.
- Khabar ke peeche bhaagna NAHI: shuruati jaanch (19 din, 1,343 ghatna) me achhi khabar ke baad kharid 5 din me -0.4% (t -2.4). 3 mahine baad dobara faisla.

## 3. F&O (sirf paper, chhota)
- IDX_USFADE_SHORT: America (S&P) apne 90% quantile se zyada chadha -> agle din BankNifty future 9:15 open par short, 1% stop, 3:15 band. 2011-26 walk-forward +0.19%/sauda. 2026 me ab tak ghaata — forward dekhna.
- 'US gira -> long' hissa: edge nahi (r344).

## 4. Gold/silver
- Trend dekh ke kharidna bekaar (r343). Allocation/kist (d11) se; trend ka intezaar nahi.

## 5. Kya FAIL hai (mat karo)
- RSI2/RSI dip niyam (kharch ke baad ghaata), frog-in-pan, lottery filter, bade share (top 100) me breakout/momentum, micro-cap 'lagatar chadhna' (circuit ki hawa).

## 6. Anushasan
- Niyam paper me 2-3 mahine; jeet% aur ausat jeet/haar scoreboard me. Asli paisa sirf Tosif ki haan par, chhoti rakam se.
- Koi niyam bina d06 guardrail badla nahi. Har mahine: kya chala, kya nahi (scoreboard + andaza_log calibration).
