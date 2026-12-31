# r544 (31 Dec 2026) — i458 HEDGE_IC VIX neechli seema 11→14/15, WALK-FORWARD
Data: r535 base HEDGE_IC saude (HF WEEK 1-min asli bhaav, 1σ + wing200 + stop, kharch shamil), 2022-2025 = 151 hafte. Niyam aur PASS shart r544.py me nateeje se pehle likhe.
| roop | saude | kul pt | ausat (t) | Sharpe hafta | max DD | HOLD (Jul24-25) kul |
|---|---|---|---|---|---|---|
| BASE (paper jaisa, VIX 11-22) | 151 | +1945 | +12.9 (2.8) | 1.46 | −415 | +739 |
| W walk-forward seema (har saal ateet se chuni: 14,14,13,12) | 94 | +1899 | +20.2 (3.4) | 1.72 | −224 | +607 |
| R VIX ≥ 52-hafte median | 62 | +843 | +13.6 (1.6) | 0.85 | −224 | +208 |
| fixed 15 (dekha hua, i458 ka dawa) | 50 | +1684 | +33.7 (4.7) | 2.14 | −224 | +431 |
| aadha size VIX<L (jaanch, baad me) | 151 | +1922 | — | 1.86 | −265 | +673 |
- Random utne hi hafte vs W: percentile 0.98 (chhaanti me kuch asli hai — kam VIX par premium patla).
- PASS shart (kul > BASE, Sharpe behtar, DD kam, HOLD ≥ BASE): kul −46, HOLD −132 → **FAIL** (seema badhana paper me nahi). Fixed 15 sirf 2021-24 ke dekhe hue data par achha; 2025 me 30 VIX<15 hafte +318 kamaate the.
- KYON: sahi seema daur ke saath khisakti hai (walk-forward 14→12) — 2025 me VIX khud neeche raha, wahan bhi premium kaafi tha. DD ka tal Oct 2024 (Iran + record FII bikri) — VIX chhaanti use nahi rokti.
- Kaam ki baat (analysis): aadha-size VIX<L se Sharpe 1.46→1.86, DD −415→−265, kul lagbhag wahi; par HOLD kam aur baad me socha → paper nahi badla; forward me dekhna.
