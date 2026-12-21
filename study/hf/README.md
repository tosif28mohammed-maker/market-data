# Hugging Face datasets (21 Dec 2026, Tosif ne haan kaha; sab MIT/free, dusron ke upload) — quality jaanch
1. xxparthparekhxx/indian-stock-market-minute-data (Upstox): 3,182 NSE symbol (2,763 EQ, 135 INDEX), daily 2000-01..2026-11-13, 1-min 2022-01..2026-11-14, mahine me update. Split/bonus adj, dividend NAHI.
   - Hamare survfree se milaan (2016-26, 2,996 share, 42.7 lakh din): 99.75% din return farq <1%, 0.02% din >5% (zyadatar dividend/kuch ajeeb share: VIJIFIN, EXCEL, RAMASTEEL).
   - SURVIVORSHIP: Jan 2026 se pehle band share nahi (survfree ke 1,190 band share me se sirf 29). => itihaas ki jaanch survfree par hi; yeh dataset index + minute + Oct-Nov 2026 ke liye.
   - 135 INDEX: Nifty, BankNifty, sector index (AUTO, PSU BANK, PVT BANK...), factor index (ALPHA 50, ALPHALOWVOL, AQL 30...) -> sector rotation / factor tulna ke liye.
   - NIFTY OPEN 2005-2010: yahan bhi wahi (27-37% din open = pichhla close). Do alag source ek jaise -> data ki galti nahi, us daur me index open aise banta tha (pre-open auction Oct 2010 se). Pre-2011 Nifty gap jaanch bekaar.
   - 1-min Nifty/BankNifty nikale (local /home/claude/hf/idx_min.parquet; repo me nahi, 100MB seema) -> r347.
2. mveen3/Six_Year_Indian_Stock_Market_Dataset-News_and_Ticker: Nifty50, 2020-01..2026-03, roz x share FinBERT sentiment (direct/sectoral/global) -> r346.
3. average-developer/stocks-NIFTY500-1D-candles: ajeeb chhota format (saal ki file ~2KB, timestamps ke delta) — abhi kaam ka nahi; hamare robot ka daily data kaafi.
Papers (sirf sahara): arXiv 2310.14748 (India portfolio tareeke), 2111.04976 (sector munafa) — padhna baaki.
