# r536 (30 Dec 2026 raat deep, AI-043445/55784E/B7802A IBBM 'wheel with futures') — mahina put sell delta<=25 + weekly put hedge
Niyam (r536.py me pehle likha): mahina-expiry ke agle din 10:00, mahine ka put delta<=25 (BS, data iv) — data ATM±10 (±500pt) tak, 33/60 mahine me 25-delta door tha to ATM−10 (ausat delta 0.26, doori ~453pt, credit ~141pt). Hold expiry tak; B = stop 3x credit; C/D = har hafte weekly OTM put 5% budget. Kharch 1pt/tang/taraf. DEV 2021–Jun24 (n42), HOLD Jul24–2025 (n18).
| roop | DEV ausat (t) | HOLD ausat (t) | jeet | ausat jeet / haar | bura |
|---|---|---|---|---|---|
| A naked | +103.5 (5.39) | +12.4 (0.15) | 93% / 83% | +134 / −290 (DEV), +127 / −560 (HOLD) | −1,380 (Oct 2024) |
| B stop 3x | +103.5 (5.39) | −2.5 | 93% / 78% | | −1,380 |
| C/D + weekly hedge | +6.4 (0.34) | −143.6 (−1.53) | 67% / 50% | | −1,591 |
- **Beta saaf karke** (A − 0.26×Nifty future chaal): DEV +45 (t1.91), HOLD −14 (t−0.23). Corr A~future 0.51/0.72 → kamaai zyadatar 2021-24 ki tezi ka beta. Sharpe HOLD: A 0.12 vs utna hi Nifty future 0.39.
- Hedge: data me sabse sasta weekly put (ATM−10) bhi ~115pt/mahina ka padta (budget 5% = ~7pt) → 5% hedge is data se BANANA SAMBHAV NAHI; jo bana woh mehnga hedge hai aur poori kamaai kha gaya. (Asli 5% hedge bahut door ka put = crash me hi kaam.)
- Stop 3x (B) ne Oct 2024 nahi bachaya (ek din ka gap/tez gira).
- KYON FAIL (fail_why_lib): haar ka 67% badi ghatna ke daur me (andar jeet 83% vs bahar 94%); 5 bade ghaate: Oct 2024 Iran missile + record FII bikri (−1,380 = 10x credit), Apr-May 2022 RBI achanak hike + Fed 75bp, Oct 2023 Hamas hamla. Nifty 200DMA neeche jeet 80% vs 92%.
- Faisla: **बेकार** — 90% jeet par haar 2-4x (target bar: jeet ka % ooncha hai par ausat haar >> ausat jeet; beta hata kar HOLD manfi). Naked put paper pehle se band (d06 24 Dec) — sahi tha. ITM-50 par futures badalna futures data ke bina nahi jaancha.
Files: r536.py, r536.out.txt, r536_trades.csv, r536_failwhy.txt
