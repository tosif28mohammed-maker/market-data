# r359 — asli Nifty weekly option bhaav (21 Dec 2026)

Data: HF vigneshvi/nifty-options-data, NIFTY weekly ATM±10, 1-min, Dec 2020 – Dec 2025 (1228 din). License nahi likha -> kachcha data repo me nahi, sirf nateeje.
DEV 2021-23, HOLD 2024-25. Niyam r359.py / r359b.py docstring me pehle likhe.

## Nateeja
- **WEEKLY IC (expiry se pehle din 15:15 bech, expiry din 15:15 band)**: asli premium par bhi PASS.
  - ±150 bech / ±300 wing, 2 pt kharch: DEV +4.8 pt, 75% jeet, sabse bura −120 | HOLD +4.1 pt, 68% jeet.
  - r359b grid, 4 pt kharch (asli jaisa): 9 me se 8 roop DEV aur HOLD dono me +.
    Sabse achhe: bech ±100–150, wing ±200: +2.9..+4.3 pt/hafta, risk ka 2.4–2.8%/hafta; 150/150 aur 150/200 har saal +.
    Wing ±100 wale kamzor (kharch kha jaata hai).
- Short straddle: ausat +16 pt par sabse bura −306/−395 -> bina wing nahi.
- **IDX_USFADE_OPT (ATM option kharid)**: asli premium par −3.3% (DEV) / −3.9% (HOLD) prati trade -> **FAIL**.
  Paper ka Black-Scholes andaza zyada achha dikha raha tha. Futures wala IDX_USFADE alag hai (r344).

## Seemayein
- Sirf 1 din ka hold (expiry se pehle din -> expiry). Paper WEEKLY_IC ±1σ short, 2% wing, VIX 14-22, 2x stop leta hai — dishaa same, strike alag.
- Sabse bura hafta risk ke barabar tak ja sakta hai (−172 pt, 150/200). Ek lot = 75 (ab 65), to −172 pt ≈ ₹11-13 hazaar.
- Bhaav 15:15 ke aakhri minute close; asli bid-ask isse kharab ho sakta hai -> 4 pt kharch rakha.
