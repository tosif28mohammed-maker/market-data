# r379 — WEEKLY_IC ka nuksaan raat me ya expiry ke din? + 0DTE roop (22 Dec 2026)

Niyam r379.py ke upar pehle likha. Data HF vigneshvi NIFTY weekly 1-min (ATM±10 strike hi).

## Nateeja
- Paper strike ka P&L (bina stop/kharch) do hisse:
  - DEV: raat (15:15 -> 9:20) +2.9 pt, din (9:20 -> 15:15) +10.1 pt. HOLD: raat +3.4, din +5.6.
  - **Haar wale hafton me nuksaan lagbhag poora expiry ke DIN aata hai**: DEV din −543 vs raat −49; HOLD din −703 vs raat −5.
  - Sirf raat wala roop (shaam bech, subah 9:20 kaat): 4pt kharch ke baad DEV −1.1, HOLD −0.6 -> **FAIL**.
- 0DTE (expiry subah 9:20 bech, 2x stop): DEV −1.2 pt (n79, t −0.9), HOLD −1.9 -> **FAIL**. Credit ~36 pt, kharch kha jaata hai.

## SABAK (data ka jaal)
Pehli baar me raat ka hissa "+7.3 pt, 97% jeet" dikha — kyonki data me sirf ATM±10 strike hain; jis din Nifty 50+ pt hila us din door ka wing data se bahar gaya aur woh hafta gin-ti se nikal gaya (sirf shaant din bache, n 30/79). Gayab tang ko intrinsic+1 maan kar sab 79 hafte ginne par fayda gayab. **Is dataset par koi bhi jaanch jisme din ke beech ka bhaav chahiye: pehle dekho kitne sauda gayab hue aur kyon.**

## Verdict: FAIL (dono naye roop); paper niyam (expiry se pehle din bech, expiry din 2x stop) hi theek. Expiry din ka stop kabhi mat hatao.
