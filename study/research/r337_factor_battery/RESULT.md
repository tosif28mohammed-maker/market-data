# r337 / r338 — 20 Dec 2026 (survivorship-free sab-NSE panel 2005-2026, delisted sahit)

Group = turnover rank: G1 1-100 (~top50/large), G2 101-250, G3 251-500 (mid), G4 501-1000 (small), G5 1001-2000 (micro).
DEV 2005..2024-06, HOLDOUT 2024-07..2026-10. Niyam nateeje se pehle script ke docstring me likhe.

## SUCCESS (kaam ka / analysis)
- MOM 12-1 (tulna): G2-G5 PASS, holdout + (G3 +0.86%/mah t2.0, G5 +1.08 t3.1). G1 (bade share) me nahi. Kharch ke baad bhi + (turnover ~28%/mah).
- RESMOM (residual momentum, NAYA): G2-G5 PASS, holdout +. MOM+RESMOM (MR) kharch ke baad MOM se thoda behtar G2 (0.41 vs 0.28), G4 (0.53 vs 0.46), G5 (0.55 vs 0.39); G3 me MOM behtar. -> champion/r318 me 'MR' roop paper par jaanchne layak.
- SEAS / 'share ka apna mausam' (Heston-Sadka, NAYA): G3/G4 dev t 3.7/5.4, SMINUS (sach me mausam, sirf achha share nahi) bhi PASS. Holdout chhota (+0.15/+0.17).
  Har mahine soochi badalti (turnover 80%) -> akela niyam kharch me khatam. G4 me MOM ke andar mausam spread holdout +0.96 (t1.7).
- r337c 'mausam soochi' bahar-namoona: KHOJ 2005-16 -> JAANCH 2017-26: ACHHA mahine +1.05%/mah vs universe (t3.1, placebo 95% +0.45), holdout +0.86; BURA mahine -1.06% (t-3.7, median -2.5%), holdout -1.42%.
  Rolling (10 saal -> agla saal) bhi wahi (+0.89 t3.4 / -0.88 t-2.7). Aaj ki soochi: r337c_mausam_soochi.csv (top-500 liquid, >=10 saal).
  SEEMA: same-group se tulna (r337d) me BURA ka asar kamzor (G3 holdout -1.72 t-2.1, baaki chhota) -> asar ka hissa size/group se.
  r337d: MOM portfolio me BURA-mausam hatana = koi farq nahi (0.00%). Isliye 'aaj kya hai' me sirf jaankari/tie-breaker, guardrail nahi.

## FAIL / AVOID
- FIP (frog-in-the-pan, dheere chadha momentum) aur MOMNOMAX: momentum ke andar ka spread holdout me ULTA (G2 -0.64/-1.09). Momentum ka sudhaar nahi.
- LOWMAX (lottery share se door): dev me sirf G4, holdout ulta. Bekar.
- SEAS bade share (G1/G2) aur micro (G5) me nahi.
- r338: robot ka sabse dohraya SUCCESS parivar 'RSI2 dip + 200SMA ke upar, nikas close>SMA5' (AI-7C920F, 2CAB56, 14EC85, 5A0296, 63804A, 6AD283, 29782A, 695C4B):
  survfree par 4x3x2=24 roop x 5 group x ~27 sector -> 0 PASS. Kharch se pehle chhota + (G1 ~+0.23%/sauda), kharch ke baad har group/sector me ghaata, holdout bhi.
  Robot ka Healthcare/Metals PASS = survivor-panel + kharch ki hawa. (r317 F&O wala nateeja pakka.)
- group_retest meta: 355 group-PASS me holdout + sirf 55% (non-pass 48%) -> group-PASS zyadatar tukka. Bharose layak sirf: DISC t>=2.5 + holdout t>=1.5 (23 roop, unme bhi zyada RSI2 parivar = ab FAIL).

## Agla (pending)
- MR (MOM+RESMOM) ko champion/r318 portfolio sim (tax+kharch) me jaanchna; paper tab.
- Mausam soochi: har mahine ki shuruaat me aaj ki ACHHA/BURA list 'aaj kya hai' me jaankari ke roop me; forward score rakhna (study/research/r337_factor_battery/mausam_forward.csv banana).
- Sector label: survfree me sirf 38% share ka sector pata (2 alag naam-pranali) -> dead_sector robot poora ho to r338 sector-war dobara.
- group_retest robot ko survfree panel + kharch par chalana (HISSA 3) — warna SUCCESS list me aisi hi hawa aati rahegi.
