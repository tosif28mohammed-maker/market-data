# r219 — P19: Motilal Wealth Creation Study की 100-list ख़रीदो → आगे 1/3/5 साल (WCS 17–29, entry Jan 2013 … Jan 2025)
- Lists: books/motilal_wcs_17..30 के Appendix (Biggest = Fastest = वही 100 कंपनियाँ, सिर्फ़ क्रम अलग) → parse.py → wcs_lists.csv (467 नाम).
- Mapping: data/fund/names.csv से fuzzy + हाथ से overrides.py (merged/delisted: HDFC→HDFCBANK 1.68, ING Vysya→Kotak 0.725, Mindtree→LTIM 0.73, GSK Cons→HUL 4.39, Shriram City→Shriram Fin 1.55, Bharat Fin→IndusInd 0.639, Cairn→Vedanta, AB Nuvo→Grasim 0.70, Allahabad→Indian Bank, GRUH→Bandhan, IDFC→IDFC First; DHFL/Gitanjali/Ruchi Soya = −100%). Coverage 94–100 of 100 हर list.
- Price: u500 adj (dividend सहित); न मिले तो nse_hist F&O futures close. Benchmark: Nifty price + 1.3%/साल dividend. (u500 panel EW benchmark survivorship से बहुत फूला — फ़ैसले में नहीं लिया.)

| होल्ड | cohorts | list CAGR avg | Nifty TR avg | list > Nifty | एक-एक शेयर Nifty से आगे (avg) |
|---|---|---|---|---|---|
| 1 साल | 13 (2013–2025) | 16.0% | 14.1% | 7/13 | 48% |
| 3 साल | 11 | 14.6% | 13.6% | 5/11 | 44% |
| 5 साल | 9 (2013–2021) | 15.7% | 14.2% | 6/9 | 44% |

5 साल का फ़र्क (list − Nifty CAGR, pp): 2013 +6.1, 2014 +6.4, 2015 +2.8, 2016 −1.0, 2017 +0.2, 2018 −4.3, 2019 −1.8, 2020 +4.2, 2021 +1.3.
**फ़ैसला: बेकार** (list ख़रीदना Nifty से टिकाऊ बेहतर नहीं; औसत +1.5pp ज़्यादातर 2013–15 वाले cohorts से; 2016–19 के 4 में से 3 पीछे; हर शेयर का Nifty से आगे रहने का मौका ~44%, bar 40%+ के पास पर औसत जीत छोटी). P/E (Appendix A EPS) वाला हिस्सा अगला कदम.

## r219b — list के अंदर split (median, हर cohort; parse2.py → wcs_pe.csv, r219b.py)
| factor | होल्ड | नीचा आधा CAGR | ऊँचा आधा CAGR | Nifty | नीचा जीता |
|---|---|---|---|---|---|
| P/E (सस्ता बनाम महँगा) | 3y | 15.07 | 13.86 | 13.63 | 7/11 |
| P/E | 5y | 16.00 | 15.52 | 14.18 | 4/9 |
| RoE | 3y / 5y | 14.39 / 15.88 | 14.63 / 15.47 | | 4/11, 3/9 |
| पिछला price CAGR (धीमा बनाम तेज़) | 3y / 5y | 14.22 / 14.73 | 14.91 / 16.60 | | 5/11, 4/9 |
**फ़ैसला: बेकार** — list के अंदर सस्ता P/E, ऊँचा RoE या तेज़ momentum कोई टिकाऊ बढ़त नहीं देता (सब 50% के आसपास).
