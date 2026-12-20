# r343 / r344 + saaf robot ki pehli run — 20 Dec 2026

## r343 gold/silver TREND (SMA 20..300, TSMOM 1..12 mah, SMA200+TS6), USD/INR/KWD, kharch 0.2%, dev 2004-18, holdout 2019-26
- Kisi bhi roop ne buy&hold ka Sharpe nahi haraya (plateau 0-3% gold, 0-25% silver). Walk-forward L chunav bhi buy&hold se neeche (dev aur holdout).
- Sirf DD: silver USD me trend ne DD kuch kam kiya (76% roop), gold INR me nahi. Holdout me SMA200&TS6 gold KWD Sharpe 0.91 vs 0.82, DD -24 vs -33 (dev me fail -> sirf note).
- FAISLA: FAIL. Gold/silver ke liye 'trend ka intezaar' se fayda nahi; kharid ka faisla allocation/kist (d11 jaisa) se, trend signal par nahi. Aaj (18 Dec): gold/silver dono SMA200 ke neeche, 6 mah return - (jaankari).

## r344 IDX_USFADE walk-forward (quantile sirf pichhle 5 saal se, kharch 0.03%)
- DATA GALTI PAKDI: data/NIFTY.csv me 2007-2010 ka OPEN kharab (20-37% din open = pichhla close, ausat gap 0.08% vs asli ~0.5%). Nifty-open wali har purani jaanch me 2011 se pehle ka hissa galat ho sakta hai. BankNifty theek.
- NIFTY 2011+: 694 saude, jeet 48%, anupaat 1.19, ausat +0.03%/sauda (t1.0), 11/16 saal +.
- BANKNIFTY 2011+: 696 saude, jeet 47%, anupaat 1.40, ausat +0.10% (t2.3), 10/16 saal +. 2008+: +0.06% (t1.3), 2008-09 ghaata.
- ASLI EDGE SHORT HISSE ME: 'US chadha -> short' BankNifty +0.19%/sauda, Nifty +0.09%; 'US gira -> long' ~0 (+0.01/-0.02).
- FAISLA: pehle likhi PASS shart poori nahi (Nifty kamzor, + saal 58-69%). 'Analysis': BankNifty short-only roop paper me alag line ke layak (IDX_USFADE_SHORT). Chalta paper nahi chheda.

## Saaf robot (group_retest_clean) pehli run: 200 niyam
- Group-PASS sirf 7 / 6,175 (0.1%) — purane robot me ~3.5%. SUCCESS 32 (zyadatar sirf kuch share), purane ke 22 SUCCESS bache, 10 naye.
- Do theme dohraye: Metals & Mining me 52-hafta high breakout (AI-8C6A46, FC-7F3ACD; holdout +0.3%) -> sandeh list (r318 breakout+sector se mel).
  MICRO/SMALL me 'lagatar higher high/low' aur 'doji high ke upar close' (dev +4.5..+6.8%, holdout +1.5..+2.7%) -> circuit/illiquid ka shak; circuit din hata ke jaanch baaki.

## r345 (20 Dec raat) circuit din hata ke saaf robot dobara (5 niyam)
- Micro/small 'lagatar higher high/low' (AI-7A53BA, FC-26E3D9) aur 'doji high ke upar close' (FC-0E0A71): upper-circuit jaise din (close=high, +4.5%+) par kharid hata di -> teeno FAIL. Pehle ka PASS = circuit ki hawa (asli me us din kharid hi nahi milti).
- Metals & Mining 52-hafta high (AI-8C6A46) bacha: V +2.36% / H +0.35% -> sandeh list (Metals breakout).
- group_retest_clean me ab circuit din par entry band (LOCK) — aage ki har run par lagu.
