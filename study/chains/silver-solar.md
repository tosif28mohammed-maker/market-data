# Chain: Silver → Solar cells/modules (input cost)
शुरू 18 Nov 2026 (notebook research/chain-silver-solar); repo copy + गहराई 17 Dec 2026 (r314-run).

## 1. Input हिस्सा (VERIFIED, स्रोत+तारीख़)
- TOPCon cell में silver ~9 mg/W (2025, CPIA); PERC 6.85, BC 11.92, HJT 6.39 mg/W — SMM 8 Dec 2025 (news.metal.com/newscontent/103668930).
- TOPCon 210RN: silver paste = cell लागत का >30%, non-silicon लागत का >50% (उसी लेख में, silver ~¥13,500/kg पर).
- PV silver माँग 2026 में ~19% कम (thrifting, copper) — pv-magazine 16 Apr 2026 (REPORTED).

## 2. हिसाब (code से: data/global/CMD_SILVER × FX_USDINR, तिमाही औसत)
| तिमाही | silver $/oz | ₹/g | 9 mg/W पर ₹/W |
|---|---|---|---|
| Q4 FY26 (Jan-Mar 2026) | 83.2 | 245 | 2.21 |
| Q1 FY27 (Apr-Jun) | 73.4 | 224 | 2.02 |
| Q2 FY27 (Jul-Sep) | 62.7 | 193 | 1.74 |
| Q3 FY27 (Oct-16 Dec, अधूरा) | 50.4 | 153 | 1.38 |
- Q2→Q3 FY27: silver लागत ~₹0.36/W कम (−21%); Q4 FY26 से ~₹0.83/W कम.
- अंदाज़ा (ANDAZA, verify नहीं): 1 GW cell/तिमाही पर ₹0.36/W = ~₹36 cr/तिमाही लागत राहत. PREMIERENE cell क्षमता 10.6 GW/साल (~2.6 GW/तिमाही पूरी चले तो) → ~₹90-95 cr/तिमाही ≈ Q2 revenue (₹2,632 cr) का ~3.5%. कितना margin में बचेगा, कितना दाम घटाकर ग्राहक को जाएगा — UNVERIFIED (module/cell दाम भी गिर रहे).
- Waaree: अभी cell:module ~22% → असर ~¼; FY27 अंत तक cell 65% होने पर ज़्यादा.

## 3. भारतीय कंपनियाँ
| कंपनी | क्या | silver निर्भरता | हाल |
|---|---|---|---|
| PREMIERENE | cells+modules | ज़्यादा | Q2 FY27 rev ₹2,632 cr, EBITDA 27.96% (Q1 29.01%) |
| WAAREEENER | modules, cells 5.4→15.4 GW | अभी कम, बढ़ेगी | Q2 FY27 rev ₹7,571 cr, EBITDA 17.8% (AI सार, पक्का करना) |
| WEBELSOLAR | cells+modules | ज़्यादा | UNVERIFIED |
| HINDZINC | silver बेचने वाला (उल्टी तरफ़) | silver ~45% मुनाफ़ा | chain-metals: Q3 में silver औसत −21% = मुनाफ़े पर दबाव |
| BORORENEW | solar glass | silver नहीं | UNVERIFIED |

## 4. जाँच
- r018: silver ≥3% नीचे → Premier अगले 5 दिन +1.13% (n53) — UNCLEAR.
- Forward (Jan-Feb 2027 नतीजे): Premier/Websol EBITDA margin Q3 FY27 vs Q2 (27.96%) — silver राहत दिखी या दाम में गई? HZL Q3 मुनाफ़ा vs silver −21%.

## 5. बाकी inputs (अगला)
copper ribbon, aluminium frame (chain-metals), solar glass, EVA/backsheet, polysilicon/wafer, junction box.
