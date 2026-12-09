# Packet_2026-12-08_15 — Answer (Claude in Tosif's chat, 9 Dec 2026 night; not the friend's Claude)

2 videos analysed. Numbers marked '(transcript may be wrong)' are as heard in the auto-captions.

### Video 1: NIFTY VWAP Strategy: 70% Losing Trades, Yet Profitable? | 2-Year Backtest | Trading with FYERS | xBXg2q3D3yM
Useful: YES

**A. Key points**
1. Nifty futures, 5-minute chart, three indicators: VWAP (length 14), Chaikin Oscillator (3, 10), 10 EMA.
2. Buy: price above VWAP AND Chaikin crosses its zero line from below on a fully closed 5-min candle. Sell is the mirror image (below VWAP, Chaikin crosses zero from above).
3. No fresh entries at the open. Entries are watched from 10:00 AM.
4. Exit when the opposite cross closes. The speaker says the fixed target and the trailing stop were removed in the final version.
5. Risk: exit at a ₹4,500 loss (per lot, (transcript may be wrong)). Compulsory square-off at 3:15 PM.
6. Claimed 2-year backtest: gross profit about ₹1.95 lakh = 97.4% gross. Net 48.3% (about 21.8% a year). Win rate about 30.8%. Profit comes from a few big winners.

**B. Rules**
- **R1.1: VWAP(14) + Chaikin(3,10) zero-cross, Nifty futures 5-min, both directions**
  - Type: intraday | Market: Nifty futures | Timeframe: 5 min
  - Entry: long = close > VWAP and Chaikin crosses above 0 on the closed candle, after 10:00. Short = mirror.
  - Stop: ₹4,500 per lot (transcript may be wrong) | Exit: opposite Chaikin cross close, or 3:15 PM square-off
  - Conditions: no trade before 10:00; one position at a time
  - Data needed: Nifty futures 5-min OHLCV (volume needed for Chaikin and VWAP)
  - Testable: yes (if we have 5-min futures volume; on index 5-min data without volume, no)
  - Claim: 97.4% gross / 48.3% net in 2 years, win rate 30.8%
  - Clarity: medium (unclear whether "VWAP length 14" is a rolling VWAP or a session VWAP)
- **R1.2: Low win rate is fine if the average win is much bigger than the average loss** — general principle, not a separate test.

**C. Forecasts to track**: none.

**D. Comment**: The gross-to-net gap (97% to 48%) shows that costs/slippage eat half the profit, so even a small extra slippage can wipe it out. Only 2 years (one regime). The 30% win rate depends on a few big trend days. Worth testing for us with a 0.05% per-side cost.

### Video 2: Morning Call LIVE | Anuj Singhal | CNBC Awaaz | xkO7qq0ojBQ
Useful: PARTLY (mostly news; a few level and intraday calls)

**A. Key points**
1. Nifty is above its 10-day EMA (about 25,666, (transcript may be wrong)), so the speaker would not take a positional short.
2. The biggest put writers (max put OI) are treated as support: Nifty 25,700/25,500 strikes, Bank Nifty 64,000/63,800. Call writers at 26,000-26,200 act as resistance.
3. A breakout comes only above 26,040-26,090. A breach of 63,810 on Bank Nifty points to 63,500-63,331.
4. Single-stock futures calls (intraday): BEL buy 420-421, SL 412.80, target 435. Sun Pharma sell around 1,930, SL 1,955, target 1,880. Execute only after 9:20.
5. News: block deals (Paytm about 2%, Lenskart about 1.5% at ₹706, Meesho about 1.2% at ₹255, Emcure promoter about 2.75%); Hero MotoCorp November sales -7.8%; Royal Enfield +10%; RBI MPC meeting starts, policy on Friday; Fed hike odds 25 bp 88% / 50 bp 11.5%.

**B. Rules**
- **R2.1: No positional short in Nifty while it is above its 10-day EMA** — Type: positional | Market: Nifty | Entry: short only if close < EMA10 | Stop/Exit: number not given | Data: Nifty daily | Testable: yes (does a short below EMA10 vs above EMA10 differ over 1-5 days?) | Clarity: high
- **R2.2: The biggest put-OI strike is support; a close below it plus a break of EMA10 means a fall to the next level** — Type: options/positional | Data: daily option-chain OI history | Testable: partly (OI history) | Clarity: medium
- **R2.3: Do not enter intraday stock-futures trades in the first 5 minutes (enter after 9:20)** — Type: intraday | Data: 1-min/5-min | Testable: yes (compare the 9:15-9:20 entry vs a 9:20+ entry for the same signal) | Clarity: high
- **R2.4: Block-deal day (promoter/large holder selling 1-3%)** — the stock is weak on the deal day and the following days | Type: event | Data: NSE block/bulk deal history | Testable: yes (see idea i234 GQG-Adani) | Claim: implied | Clarity: low

**C. Forecasts to track**
- BEL 435 target / SL 412.80 (9 Dec 2026, intraday)
- Sun Pharma 1,880 target / SL 1,955 (9 Dec 2026, intraday)
- RBI policy (the speaker expects a 25 bp hike; 50 bp not ruled out) — date per transcript: that Friday

**D. Comment**: Mostly news and levels. The put-OI support and the block-deal effect are the testable ideas. The one-day stock calls are not rules.

---
1. **Top rules**
   1. R1.1 VWAP + Chaikin zero-cross, after 10:00 — has a full exit plan and a claimed backtest; worth checking on our own data.
   2. R2.4 block-deal day weakness — event study possible with NSE block-deal history.
   3. R2.1 no short above EMA10 — simple daily filter for our paper shorts.
   4. R2.3 avoid the first 5 minutes — simple intraday filter.
   5. R2.2 max-put-OI support — needs OI history.

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-08_15,xBXg2q3D3yM,"NIFTY VWAP Strategy 2-Year Backtest","VWAP(14)+Chaikin(3,10) zero-cross both directions after 10:00",intraday,Nifty futures,5min,"long: close>VWAP & Chaikin crosses above 0 on closed candle; short mirror","Rs 4500 per lot (transcript may be wrong)","opposite cross close or 3:15 PM","no entry before 10:00; one position","Nifty futures 5-min OHLCV",yes,"97.4% gross / 48.3% net in 2 yrs; win 30.8%",medium
Packet_2026-12-08_15,xkO7qq0ojBQ,"Morning Call LIVE CNBC Awaaz","No positional Nifty short while close above 10-day EMA",positional,Nifty,daily,"short only if close<EMA10",number not given,number not given,,"Nifty daily",yes,,high
Packet_2026-12-08_15,xkO7qq0ojBQ,"Morning Call LIVE CNBC Awaaz","Biggest put-OI strike = support; close below it + EMA10 break = fall to next level",options,Nifty/BankNifty,daily,"short below max-put-OI strike & EMA10",number not given,"next put-OI level",,"daily option-chain OI history",partly,,medium
Packet_2026-12-08_15,xkO7qq0ojBQ,"Morning Call LIVE CNBC Awaaz","Intraday stock futures: enter only after 9:20 (skip first 5 minutes)",intraday,stock futures,5min,"signal entry after 9:20",,,,"1-min/5-min stock data",yes,,high
Packet_2026-12-08_15,xkO7qq0ojBQ,"Morning Call LIVE CNBC Awaaz","Block-deal day (holder sells 1-3%): stock weak on day and next days",event,stocks,daily,"short/avoid on block-deal day",number not given,number not given,,"NSE block/bulk deal history",yes,implied,low
```
ALL VIDEOS DONE: 2
