# r525 — HISSA 4: fundamentals वाले सबसे आम YouTube/AI नियम (growth screen, PEG, loss→profit, dilution, ऊँचा P/E, घाटे वाली company) — 30 Dec 2026 रात
नियम पहले लिखा (r525.py ऊपर). Data: results_financials 2015-26 (filing के **अगले दिन** से माना, मरे शेयर शामिल) + survfree भाव. हर महीने-अंत, turnover rank 1-200 (BADA) और 201-500 (MID); basket बराबर वज़न, अगले महीने का excess = basket − उसी bucket के सब fundamentals-पता शेयर. Dev 2017-01..2024-06, holdout बाद. Placebo = उतने ही random शेयर (100x).

| नियम | BADA dev | MID dev | holdout (BADA / MID) | फ़ैसला |
|---|---|---|---|---|
| S1 GROWTH (sales >15%, profit >20% TTM) | −1.1%/साल t−0.3 | +1.4 t0.3 | +6.5 / +6.4 | बेकार (dev में कुछ नहीं) |
| S2 GARP (S1 + P/E<30 + PEG<1) | −7.1 t−1.5 | +7.0 t1.5 (placebo 0.96) | +5.6 / +5.7 | बेकार (दोनों bucket उलटी दिशा, t<2.5) |
| S3 TURNAROUND (TTM घाटे से मुनाफ़े में) | n 6 महीने | n 18 महीने, +3.5 t0.2 | — | बेकार (बहुत कम सौदे) |
| S4 DILUTION >10%/साल (avoid) | −1.2 t−0.1 | −5.6 t−1.1 | −3.2 / +4.0 | बेकार |
| S5 P/E >100 (avoid) | −1.1 t−0.1 | **−15.7 t−3.2** | +11.5 / +8.9 | बेकार (BADA में नहीं, holdout उलटा) |
| S5b घाटे वाली company (avoid) | −9.3 t−1.1 (placebo 0.00) | −7.3 t−1.2 (placebo 0.00) | +3.8 / **−14.2 t−1.5** | अभी analysis में |

- ख़र्च (0.4%/तरफ़ × turnover) के बाद long नियम और कमज़ोर. Coverage: BADA ~143, MID ~219 शेयर/महीना; 2018-20 कुछ तिमाही ग़ायब (todo).
- KYON: S1 BADA की हार 2020 COVID-बाद rally (अप्रैल-जून 2020 −4..−6%/महीना) में — तब घाटे वाले/चक्रीय शेयर उछले, growth वाले पीछे; MID में Nifty 200DMA नीचे जीत 41% vs 55%. S5b (घाटे वाली) सबसे बुरी 2018-19 के small-cap गिराव में (−10..−17%/महीना), पर VIX>25 वाले दौर में उलटा उछलती (जीत 71%) — 'junk rally'.
- काम का: कुछ नहीं. 'घाटे वाली company से बचो' disha 3/4 जगह सही पर t<2 — PLAYBOOK में r391 SCREEN पहले ही FAIL था, इसलिए नया guardrail नहीं. YouTube के 'sales>15%, profit>20%, PEG<1' screen से भारत के 2017-24 में कोई साफ़ फ़ायदा नहीं.
