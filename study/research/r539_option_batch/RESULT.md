# r539 (30-31 Dec 2026 raat deep) — 5 Nifty option niyam ek batch (HF vigneshvi WEEK/MONTH 1-min, 2021-2025)
Kharch 1.5pt/tang aana-jaana; mahina-expiry ke baad wala weekly chakra hataya (HF galti). Niyam r539.py me pehle likhe. DEV 2021–Jun24, HOLD Jul24–2025. (B2/B5 r539_part2.py me — pehla run memory se mara.)
| niyam | DEV ausat pt (t) | HOLD ausat (t) | kharch 2x DEV | jeet D/H, jeet/haar | faisla |
|---|---|---|---|---|---|
| B1 AI-BD057F 5-min straddle premium < VWAP (+ < kal ka low) par becho, > VWAP par kaato | −2.23 (−4.95) | +0.84 (0.54) | −5.2 | 21%/26%, +14/−6.5 | बेकार |
| B2 AI-4A1C15 mahine ke 2re din iron fly ATM, wing ±500 (2%), expiry tak | −4.1 (−0.17) n43 | +50 (1.23) n18 | −10 | 44%/56%, +145/−122 | बेकार |
| B3 AI-8FDB58 9:20 ATM straddle, 45% SL/tang, bachi tang cost-to-cost | **+3.06 (2.74)** n663 | +4.42 (1.64) n278 | +0.06 (0.05) | 62%/58%, +21/−25 | अभी analysis में |
| B4 AI-BA3B81 'expiry range = ATM ± straddle' (jaankari) | 200 hafte: expiry close range ke andar 70%, aadhi range me 36%; straddle ~1.67% spot | | | | jaankari (~1σ jaisa, koi edge nahi) |
| B5 AI-CE8177 'VIX<15 par IC lagao' (r535 HEDGE_IC saude) | VIX<15 −1.1 (n67) vs 15-22 **+28.8 (t4.9)** | <15 +6.4 (n48) vs >=15 +86 (n5) | | | बेकार (ulta) |
- B3: pehle-likhi PASS shart kaagaz par poori (kharch 2x par +0.06) par kamaai sirf ~3pt/din vs kharch 3pt → asli brokerage+STT+slippage (Nifty ATM ~3-5pt/din) par kuch nahi bachta; TQ-01 / AI-56BD3F (kharch kha jata) se mel. Paper me nahi; agar kabhi to sirf 1-lot paper par asli bid-ask naapke.
- B5 VIX plateau (r539_b5_plateau.txt): DEV me 12-16 har seema par oonchi VIX behtar (+17..+29 vs −4..+5); HOLD me 2024-25 me VIX>=15 hafte hi bahut kam (n5), aur seema 13 par ulta. → naya idea i458: paper HEDGE_IC VIX neechli seema 11→14/15 — sirf analysis (HOLD n chhota; 2023-25 ke shaant saal me sauda lagbhag band ho jaayega).
- KYON FAIL: B1 VWAP ke neeche-upar ka khel = bahut chhote ghaate baar-baar (jeet 21%) — premium ka VWAP shor hai. B2 2022-23 me mahine bhar ki 2-4% chaal ne fly ko maara (jeet 44%), HOLD ka + 2024-25 ke shaant mahino se. B5: kam VIX par premium itna chhota ki ek chaal saari kamaai le jaati.
Files: r539.py, r539_part2.py, r539.out.txt, r539_part2.out.txt, r539_b5_plateau.txt, r539_b*.csv
