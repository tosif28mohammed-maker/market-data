# r524 — HISSA 1: B52+SECTOR (52-हफ़्ते नया high + अपना sector मज़बूत) मरे/हटे शेयरों के sector label के साथ (30 Dec 2026 रात, बुधवार deep)
नियम पहले लिखा (r524.py ऊपर). Data: सब-NSE survfree 2003–Oct 2026 (मरे हुए शामिल), rank 101-600 (turnover), K20, 0.5% आना-जाना. Dev 2005..2024-06, holdout बाद.
Label: L0 = आज की list1000 industry (496 शेयर, सिर्फ़ ज़िंदा) | L1 = L0 + dead_sector robot (high+medium, कुल 1453) | L2 = + low (1507). 52w signal में sector-पता हिस्सा 40% → 81%.

| रूप | dev CAGR | vs बाज़ार-gate (dev) | shuffle placebo pct | holdout CAGR | vs बाज़ार-gate (hold) |
|---|---|---|---|---|---|
| H13 बाज़ार-gate (सिर्फ़ MID+SMALL index) | 15.3% / DD −40 | — | — | 8.2% | — |
| H13 L0 (पुराना) | 23.8% | +7.4/साल t2.9 | (r327c 1.00) | 13.0% | +4.3 |
| H13 L1 | 23.9% | +7.5/साल t2.7 | 1.00 | **−1.1%** | **−9.0 t−1.6** |
| H13 L2 | 23.4% | +7.1 t2.6 | 0.95 | 1.3% | −6.7 |
| H26+SL15 बाज़ार-gate | 13.6% | — | — | 1.5% | — |
| H26 L0 | 27.2% | +11.7 t5.0 | — | 4.5% | +3.1 |
| H26 L1 | 23.9% | +9.1 t3.7 | 0.95 | 6.0% | +4.5 t1.1 |
| H26 L2 | 24.7% | +9.8 t4.0 | 0.97 | 5.6% | +4.1 |

- Dev पर पहले से लिखी PASS शर्त पूरी (L1 ≥ बाज़ार-gate +1pp, shuffle ≥0.95, L2 वही दिशा): sector gate सिर्फ़ 'ज़िंदा शेयर' का झुकाव नहीं था — मरे शेयरों के label डालने पर भी dev फ़ायदा ~+7..+9%/साल रहा.
- पर **H13 holdout पलट गया**: L0 में 13.0% था, L1 में −1.1%. यानी r318/r521 में दिखा H13 holdout (13–15%) का बड़ा हिस्सा आज की Nifty500 list से आया (जो शेयर बाद में Nifty500 में पहुँचे उन्हीं का sector index बना = look-ahead). **GALTI पकड़ी**: r521 का 'holdout B 15.0%' भरोसे लायक़ नहीं.
- H26+SL15 L1 holdout +4.5/साल (t1.1) — दिशा सही, छोटा.
- KYON (fail_why, महीना-excess L1−बाज़ार-gate): dev जीत 50% (H13)/59% (H26); डर के दौर में हारता — Nifty 200DMA नीचे जीत 36% vs 53%, VIX>25 34% vs 53%, Nifty high से −10% 33% vs 54%. Holdout H13 की 71% हार घटना-दौर में (FII sell-off Nov-24/Feb-25, Iran-Hormuz Mar-26, IT AI-डर Jun-26). साल-वार H13: 2021 −15, 2024 −7, 2026 −25.
- **फ़ैसला: अभी analysis में** (H26+SL15 रूप dev PASS + holdout हल्का +; H13 holdout fail). r318 paper का H13 रूप ठीक नहीं दिखता — H26+SL15 को paper में दूसरी line बनाने का सुझाव (Tosif से, d06 नियम). Champion नहीं बदला.
- सीमा: dead_sector label AI का अंदाज़ा (low 1124/2082); 1071 UNKNOWN; sector index अब भी sirf labelled शेयर से.

## Label जाँच (हाथ से, 30 Dec रात, नमूना)
- low confidence 25 नमूने: ~12 साफ़ ग़लत (KIRLOSKCUM, TATATELECM, SITICABLE, OTIS, GMRINDSTRS, NAVKARCORP, PANORAMUNI, PENIND…), ~3 पता नहीं → ~50% सही. medium 20 नमूने: ~4 ग़लत (TATASPONGE, SKSMICRO, TATAGOLD ETF, GRINDWELL सीमा पर) → ~75-80% सही.
- इसलिए L1 (high+medium) मुख्य रखा सही; L2 (low भी) में शोर. L2 का नतीजा L1 जैसा = नतीजा label-शोर से बहुत नहीं हिलता. dead_sector robot में TATAGOLD जैसे ETF नाम छूटे — ETF filter में 'GOLD' नाम पहले से हटते हैं (r327 filter में 'GOLD1' था, TATAGOLD नहीं) → छोटा असर.
