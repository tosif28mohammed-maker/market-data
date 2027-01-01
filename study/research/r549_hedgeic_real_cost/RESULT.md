# r549 (1 Jan 2027) i459 — HEDGE_IC का असली per-lot खर्च, 1 Apr 2026 STT बढ़ोतरी के साथ
- नियम (नतीजे से पहले): r535 के 188 हफ़्ते (2021-25, HF 1-min), 4pt flat खर्च हटाकर असली मॉडल: brokerage ₹20/order, GST 18%, NSE txn 0.03503%, stamp, SEBI, STT बेचे premium पर 0.10% (पुराना) / 0.15% (1 Apr 2026 से), slippage 0.25/0.5/1.0 pt प्रति leg प्रति तरफ़. Lot 65.
- STT 0.10→0.15 से extra खर्च: औसत **0.05 pt/हफ़्ता** (max 0.12 pt) ≈ ₹3 प्रति lot प्रति हफ़्ता → नगण्य. STT वजह से कोई फ़ैसला नहीं बदलता.
- असली खर्च: slippage 0.5 + expiry पर बिना exit (4 order) = 4.2pt (पुराने 4pt जैसा) → DEV +13.8/हफ़्ता t3.39, HOLD +13.7 t1.37.
  हर हफ़्ते exit (8 order) + slip 0.5 = 7.1pt → DEV t2.71, HOLD t1.09. slip 1.0 (8 order) = 11.1pt → DEV +6.8 t1.71, HOLD +6.8 t0.69.
- Breakeven खर्च ~18pt/हफ़्ता (DEV और HOLD दोनों).
- फ़ैसला: r535/r544 के फ़ैसले नहीं बदले (i459 बंद). असली ख़तरा STT नहीं, **slippage** है: 1pt/leg पर edge आधा और HOLD t<1.
- अगला: paper HEDGE_IC journal में हर leg का bid/ask या fill बनाम mid दर्ज हो; 26 हफ़्ते का औसत slippage >0.75pt/leg निकले तो HEDGE_IC का आकार/नियम फिर देखें.
