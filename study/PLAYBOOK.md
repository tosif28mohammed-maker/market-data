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
- SABUT (r346, theek yahi N15 roop, 2017-Jun 2024, kharch+tax): MID 25%/saal, girawat -33%; SMALL 31%/saal, girawat -38%; dono mila kar 28%/-35%; NIFTYBEES 17%/-38%. Nifty se farq +9.6%/saal, t 1.9 = umeedwar, pakka nahi. (Pehle yahan likhe 27/28% 30-share wale roop ke the.)
- JOKHIM: 2008 jaise saal me yahi tareeka -67% gira (Nifty -59%). 1/3 gold saath ho to -46% ke aas-paas (2007-24: ~19%/saal). SUDHAAR 21 Dec (r369): pehle -40% likha tha, wo sirf December ant me barabar karne ki kismat thi; 12 alag mahino me -40 se -48. Isliye paper pehle, phir chhoti rakam, aur gold hissa saath.
- JAANCHA, ZAROORAT NAHI: share 10/20/30 karna, mahine ke beech rebalance ya paisa kai hafton me baantna (r346), sector-seema (r349), pite sector me kharid rokna (r351), kam-turnover wale hi lena (r355: girawat thodi kam, par return bhi kam).

- MANDI ME BAHAR NIKALNA (r364, 21 Dec): Nifty<200DMA par kitaab bech kar gold/cash me jaana 8 roop me jaancha — sthir gold hisse se behtar nahi, isliye nahi lagaya. Gold hissa (r365): gold sirf 5%/saal de tab bhi 1/3 hissa girawat -67 se -42% (December rebalance; dusre mahino me ~5-7 ank zyada gehri, r369) karta hai, keemat ~3.7%/saal; 20% hissa -51% (aam mahine me -54/-55), keemat ~2%.
- GOLD HISSA KAB BARABAR KAREIN (r369): saal me ek baar kaafi. 5/10/15-ank band ya chhamahi se koi pakka fayda nahi; kabhi na karna sabse kamzor.

## 2. Roz ke shares (decision.py) — chetavni niyam
- Small-cap me kam delivery% = -1 score (r341). Is mahine ka 'bura mausam' = -1 (f81/r337c). Kamzor fundamentals, kamzor industry = minus.
- Khabar ke peeche bhaagna NAHI: shuruati jaanch (19 din, 1,343 ghatna) me achhi khabar ke baad kharid 5 din me -0.4% (t -2.4). 3 mahine baad dobara faisla.

## 3. F&O (sirf paper, chhota)
- IDX_USFADE_SHORT: America (S&P) apne 90% quantile se zyada chadha -> agle din BankNifty future 9:15 open par short, 1% stop, 3:15 band. 2011-26 walk-forward +0.19%/sauda. 2026 me ab tak ghaata — forward dekhna.
- 'US gira -> long' hissa: edge nahi (r344).
- INTRA_GAPFADE (gap-up short): asli 1-minute bhaav 2022-24 par karne layak roop +0.10%/sauda, t 1.0; live 36 din ~0 → asli paisa NAHI (r366). Kaagazi munafa upper circuit me jam shares se tha.
- Mahine wale Nifty dhaanche (bear put spread, put ratio 1-3-2, call butterfly, triple calendar): asli bhaav par 2020-24 me kharch ke baad koi edge nahi (r353).

## 4. Gold/silver
- Trend dekh ke kharidna bekaar (r343). Allocation/kist (d11) se; trend ka intezaar nahi.

## 5. Kya FAIL hai (mat karo)
- RSI2/RSI dip niyam (kharch ke baad ghaata), frog-in-pan, lottery filter, bade share (top 100) me breakout/momentum, micro-cap 'lagatar chadhna' (circuit ki hawa).

## 6. Anushasan
- Niyam paper me 2-3 mahine; jeet% aur ausat jeet/haar scoreboard me. Asli paisa sirf Tosif ki haan par, chhoti rakam se.
- Koi niyam bina d06 guardrail badla nahi. Har mahine: kya chala, kya nahi (scoreboard + andaza_log calibration).

## 22 Dec 2026 badlav (Tosif: "Haan, badlo")
- **Naya paper line: Metals 52w** (r376) — Metals & Mining share 250 din ki nayi oonchai par agle din open kharid, 60 din rakho, Rs 1 lakh, max 10. scripts/metals52w_paper.py, report paper/metals52w_report.md. Live signal 23 Dec se.
- **Band: IDX_USFADE_OPT** (US-fade option kharid) — asli option bhaav par −3.3%/−3.9% prati sauda (r359). Purana journal rakha, nayi entry nahi.
- WEEKLY_IC paper jaari: asli bhaav par apna niyam PASS (r374).
