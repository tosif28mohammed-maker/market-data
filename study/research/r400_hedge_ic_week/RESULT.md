# r400 (23 Dec 2026 deep, i422) — paper HEDGE_IC: poora hafta ±1σ short + wing (+200/+300/+500 pt) asli bhaav par
r384 ka proxy (expiry ke agle din 9:20 entry, expiry din 15:15 / 2x-credit stop), VIX 11-22, kharch 4pt. Data HF vigneshvi NIFTY WEEK (ATM±10). Wing data se bahar ho to us minute ka intrinsic (entry par 0) → isliye 'X' = data-bahar har tang par extra entry-kharch (asli data-andar wing ~5pt/tang).
PEHLE LIKHA PASS: DEV ausat>0, t≥2, zyadatar saal +; HOLD same disha.
- DATA GALTI PAKDI: 19 hafte (mahina-expiry ke pehle wale hafte, entry din monthly-expiry ke agle din) me credit 150–290pt (aam ~60) — galat contract/bhaav. Entry ke samay pata chalne wali shart (credit > 2.5×median) se hataye. r384/r374 me bhi yeh hafte the → unke ank bhi thode hile ho sakte.
| saaf data (DEV n134 / HOLD n53) | DEV ausat (t) | HOLD ausat (t) | bura hafta |
|---|---|---|---|
| naked (r384 jaisa bina stop) | +7.7 (1.05) | −3.6 (−0.2) | −450 |
| **wing +200, X=0** | +19.7 (4.9) | +21.1 (2.1) | −111/−142 |
| **wing +200, X=10/tang** | **+16.1 (3.9)** | **+15.4 (1.5)** | −121/−152 |
| wing +300, X=10 (paper ka abhi ka roop) | +9.3 (2.0) | +4.8 (0.4) | −148/−186 |
| wing +500, X=10 | −7.8 | −11.5 | |
- Wing+200 (X=10) saal-war: 2021 +769, 2022 +743, 2023 +371, 2024 +541, 2025 +546 (naked 2024/25 ghaate me). Jeet ~79%.
- Wing khud: shuddh +10.6pt/hafta par median −4.1; kamai ka 73% sirf 8 bade hafton (3.5–6% chaal) se → bachav asli kaam karta hai, par yeh 'kam baar, bada' fayda hai.
- Faisla: wing+200 = **PASS-umeedwar (paper)** — DEV t 3.9, HOLD same disha (t 1.5, X=10 rudhivadi). Wing+300 kamzor (HOLD t 0.4). Seema: ATM±10 data (wing ka bhaav andaza), monthly-hafte ki galti post-hoc hatayi, ek lot, slippage 1pt/tang, margin nahi gina.
- Prastaav (d06, ek din ek badlav, Tosif ki purani 'paper me jo sahi lage' haan ke andar): paper HEDGE_IC ka wing +300 → +200; mahina-expiry wale hafte me entry credit > 2.5×median ho to sauda nahi.
Files: r400.py, r400.out.txt, r400_dbg.py, r400_dbg.csv, r400_trades.csv

## Jod: purani jaanch is data-galti ke saath (r374_r384_filter.out.txt)
- Mahina-expiry wale hafte me HF 'WEEK' file ka credit median 149pt vs aam 30pt (r374 ek-din IC) → us hafte data agle hafte ka contract deta lagta hai (1 din ki jagah ~8 din).
- r374 WEEKLY_IC (VIX 14-22): DEV sab +6.7 (t 2.04) → mahina-hafte hata kar **+9.1 (t 2.37)**; HOLD +8.2 (t 1.1) → +6.8 (t 0.8). PASS faisla bana rehta hai (DEV aur behtar), HOLD kamzor-par-same disha.
- r384 naked poora hafta: mahina-hafte hata kar DEV +7.4 (t 1.2), HOLD +8.7 (t 0.6) — abhi bhi t<2 → FAIL bana.
- Paper niyam ke liye: asli bazaar me mahina-expiry hafta theek hai (galti sirf data ki); paper ke nateeje par asar nahi.
