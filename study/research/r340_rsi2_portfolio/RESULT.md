# r339 / r340 — 20 Dec 2026

## r339 RESMOM poore portfolio me (survfree, kharch + tax, N30/N20, 2007-24H1 dev)
- 101-500 aur 501-1000 me CR (COMBO + residual momentum) COMBO se har roop me behtar: +2.6..+3.8%/saal (t 1.5-1.8); MR (MOM+RESMOM) MOM se +1.5..+4.6 (t 0.5-1.8).
- 1-200 (bade share) me CR = COMBO ya kharab.
- r339b paas-paas ke roop (regression 24/36/60 mahine, window 6/12): mid/small me CR > COMBO har roop me (+1.2..+3.3, t 0.7-1.6). Plateau theek, par t kabhi 2 nahi.
- FAISLA: pehle likhi shart (t>=2 do universe me) poori nahi -> holdout nahi khola. 'Analysis' list: mid/small champion sleeve me RESMOM jodne ka umeedwar.

## r340 RSI2 parivar: do jaanch ka jhagda suljha
- Saaf robot (pehla roop) ne RSI2 ko TOP50/LARGE/MID me PASS kaha, r338 ne FAIL. Wajah mili:
  1) purane robot ka benchmark 'wahi nikas-niyam random share par' khud ~-0.06..-0.1% deta hai (nikas close>SMA5 jaldi bechta) -> edge me hawa;
  2) purane robot me kharch dono taraf se kat jata tha (R-0.25 minus mean(R-0.25)) = asal me koi kharch nahi;
  3) signal market-girawat ke din jhund me aate hain: 10 jagah ka asli portfolio jhund wale (kharab) saude leta hai -> saude ka ausat 0.77% se 0.41% reh jata.
- Asli portfolio (K=10, kharch, tax): LARGE RSI2<5 khaali paisa cash 4.7%/saal vs group EW 12.2%; khaali paisa EW me 14.3% vs 12.2% (dev) par holdout -2.8% vs +1.5%. MID aur RSI2<10 sab kharab. => FAIL pakka.
- ROBOT THEEK KIYA: scripts/group_retest.py me PANEL=survfree roop (study/champion/surv_ohlc.py: delisted sahit OHLCV), size-war kharch 0.3/0.5/0.8%, benchmark = usi size-group ka EW buy&hold usi daur, group-PASS ke liye holdout bhi +.
  Naya workflow group_retest_clean.yml (roz 3:13 AM Kuwait) -> study/group_retest_clean/. Purana robot waisa hi chalta rahega (tulna ke liye).
  Jaanch (5 niyam): RSI2/RSI3 parivar ab koi group PASS nahi (sirf kuch share), 'first trading day' FAIL, 'close above doji high' SMALL/MICRO me PASS (MICRO +5% = circuit/illiquid ka shak, aage dekhna).
