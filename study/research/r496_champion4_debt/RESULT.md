# r496 — CHAMPION-4: champion-3 में असली debt (G-sec 10 साल TR) जोड़ना (24 Dec 2026)
नियम पहले लिखा (r496.py): 1/4 NIFTYBEES + 1/4 COMBO20 + 1/4 gold + 1/4 debt (NIFTY GS 10YR TR − 0.15%, कमाई पर 31.2% tax), साल में 1 rebalance. PASS: DEV Sharpe ≥ CH3+0.05, DD ≥3 अंक कम, CAGR घाटा ≤2 अंक, bootstrap ≥90%.
- DEV 2011–Jun 2024: CH3 14.1% / DD −21.3% / Sharpe 0.69 → CH4(tax) 11.7% / −15.8% / 0.63. CH4 बिना tax 12.2% / −15.8% / 0.68.
- Bootstrap: Sharpe फ़र्क −0.06, P(>0) 8% → बेहतर नहीं.
- Holdout 2024-07..: CH3 12.0% / −15.4% / 0.48; CH4(tax) 10.0% / −12.0% / 0.41.
- क्यों (scenario): Nifty के बुरे महीने (≤−5%, n14) में gold औसत +2.6%, debt सिर्फ़ +1.0%. Gold पहले से hedge का काम करता है; debt 31% tax के बाद (4.5%/साल) return खाता है.
- फ़ायदा सिर्फ़ गिरावट में: DD 5.5 अंक कम, 3-साल की सबसे बुरी खिड़की 4.6% → 5.0%.
**फ़ैसला: FAIL** (champion-3 वैसा ही). कम-जोखिम चाहने वाले के लिए CH4 एक विकल्प (DD −16%), champion नहीं.
