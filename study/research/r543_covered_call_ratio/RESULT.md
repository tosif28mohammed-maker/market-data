# r543 (31 Dec 2026 raat deep) — Nifty covered call (FC-975B8E / AI-3A9C8E) aur 1x2 call ratio (AI-B435A3)
HF vigneshvi MONTH 1-min (2021-2025, ATM±10). Mahina-expiry ke agle din 10:00 entry, expiry tak. Kharch 1.5pt/tang. Niyam r543.py me pehle likhe.
Covered call: premium ~0.75% spot ke paas wala call (mila ausat 0.86%, strike ~2.1% OTM; 36-39% mahine call kata).
| | DEV 2021–Jun24 saalana / Sharpe / DD | HOLD Jul24–2025 |
|---|---|---|
| sirf Nifty | +15.0% / 1.15 / −10.9% | +4.6% / 0.43 / −15.2% |
| covered call | **+11.8%** / 1.35 / −8.3% | +4.1% / 0.50 / −11.1% |
- Dawa '~1%/mahina = ~12%/saal EXTRA' galat: return ULTA kam (DEV −3.2%/saal, HOLD −0.5%); tezi ke mahine me upar ka hissa kat jaata. Sharpe/DD thoda behtar (kam jokhim) — par pehle-likhi shart (return >= B&H −1%) DEV me FAIL. Upar se premium F&O business income (tax slab) + pledge/margin jhanjhat → **बेकार** (return ke liye); 'kam jhatka' chahiye to Nifty+gold/debt mix saste me.
- 1x2 call ratio (ATM kharid, 2x ATM+300 bech): DEV −44.7pt (t−0.96), HOLD −10.3; jeet 61-76% par haar 2.5-3.6x jeet (bura −941, tez tezi me) → **बेकार**.
- KYON: covered call tez tezi (2021, 2023-24) ke mahine me peeche; ratio ka asimit upar ka jokhim wahi mahine.
Files: r543.py, r543.out.txt, r543_months.csv
