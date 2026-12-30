# r542 (31 Dec 2026 raat deep) — 'ATM straddle + tang SL' parivaar (r539 B3, r541 C2) ka asli-kharch breakeven
Kharch model ANDAZA (Zerodha-type dar 2025-26: ₹20/order, GST 18%, STT 0.1% bikri premium, NSE txn 0.035%, stamp; slippage 0.5pt/tang/taraf + SL exit par 1pt) — r542.py.
- 1 lot (75 ya 65): charges 1.4–1.8pt + slippage ~3pt = **~4.4–4.8pt/straddle** (hamare test me 3pt tha). 5 lot par ~3.4–3.6pt.
- B3 (9:20 straddle 45% SL): gross DEV +6.1 / HOLD +7.4 → 4.5pt par DEV +1.6, HOLD +2.9; 5.5pt par DEV +0.6.
- C2 (expiry 10:00 straddle 30% SL + re-entry): 4pt par DEV +3.95 (t1.6) HOLD +8.8 (t2.0); 5pt par DEV +2.95 (t1.2); 6pt par DEV +1.95 (t0.8).
- Faisla: dono **अभी analysis में → asli kharch par t<2** (1 lot par edge bharose layak nahi). Agar kabhi: sirf C2 (expiry din) roop, 1-lot paper, asli bid-ask/fill note karke 3 mahine. Abhi paper me koi badlaav nahi.
Files: r542.py, r542.out.txt
