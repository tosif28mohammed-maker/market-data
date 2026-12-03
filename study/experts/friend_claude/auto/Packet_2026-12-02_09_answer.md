# Packet_2026-12-02_09 — Answer

### Video 1: How to BACKTEST on Trading View? | Booming Bulls | z_D7hYoGILw
Useful: PARTLY. This is mostly a demo of manual bar-replay backtesting. The full strategy rules were removed by the transcript filter, but some timing, R:R and day-of-week numbers survive.

**A. Key points**
1. Method: manual backtest on TradingView bar replay. Log every trade as Target / Stop-loss / Trailing with the % move. Count targets against SLs separately for each candle time and each weekday.
2. Instrument: number not given. Moves are in $ (target $20 = 0.78%, $7 = 0.28%), and the speaker refers to the "European market open" and "Forex". This most likely means XAUUSD or another USD-quoted CFD. Assumption, not confirmed.
3. Structure: entry only when the trend shows a Higher high and a Higher low (long side shown; short side presumably the mirror image).
4. Stop-loss = 1 candle (beyond the signal candle). Example SL distances: 0.26%, 0.09%.
5. Targets tested: R:R 1:2 (target $20 / 0.78%) and R:R 1:3 (target $7 / 0.28%). The final setup seems to be 1:3 ("3 SL and 7 targets", "target 7 times").
6. Candle-time tests (candle timeframe number not given, probably 5-min or 15-min):
   - 9:20 → 12 targets / 22 SL
   - another variant → 10 targets / 25 SL, and 10 / 15
   - 9:30, 9:35 and 9:40 combined → 28 targets / 27 SL
   - 8:00–9:00 candles (8, 8:15, 8:30, 8:45, 9) → 4 targets / 7 SL
   - 12:30 candle (European open) → 1 target / 12 SL, so 12:30 breakouts are **not** taken
   - 11:45 candle (said as "47 min before European open", probably 45, transcript may be wrong) → 9 targets / 3 SL, the best result
   - another run → 17 targets / 17 SL
7. Day-of-week filter: Monday win rate 16% (only 1 target, rest SL). Wednesday is about 72% (71.66%). The speaker skips Monday (and apparently Friday) and sizes up on Wednesday.
8. Position sizing: 1 lot normally, 5 lots on the high-probability day/time.
9. Validation: if a pattern appears, backtest 90 more days before trusting it.
10. CLAIM: overall win rate rose from 50–55% to 68–72% after the time and day filters.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 11:45 candle trend-continuation breakout | intraday | Likely XAUUSD/forex CFD (not confirmed) | Candle TF number not given (5m/15m likely); 11:45 IST signal candle | Break of the 11:45 candle in the direction of the HH-HL structure (exact trigger number not given) | 1 candle (beyond signal candle) | Target 1:3 R:R | HH+HL structure present; skip Monday | Intraday OHLC ≥90 days, IST timestamps | partly | 9 targets vs 3 SL (75%) | medium |
| R2 | Skip the European-open (12:30 IST) candle breakout | intraday | Same | Same; 12:30 IST | No trade | – | – | Filter rule | Intraday OHLC | yes | 1 target vs 12 SL | high |
| R3 | Weekday filter: no trades on Monday (and probably Friday); full size on Wednesday | intraday | Same | Daily filter | Only Tue–Thu, max size Wednesday | Same as base | Same as base | Base setup R1 | Trade log by weekday | yes | Monday 16% win rate; Wednesday ~72% (71.66%) | medium |
| R4 | Base setup: HH-HL trend continuation, SL 1 candle, target 1:2 | intraday | Same | Candle TF number not given | Entry after HH+HL (trigger not given) | 1 candle (0.09–0.26% examples) | 1:2 (e.g. $20 / 0.78%) | – | Intraday OHLC | partly | Number not given (pre-filter win rate about 50–55%) | low |
| R5 | 9:30–9:40 candles setup | intraday | Same | 9:30, 9:35, 9:40 IST candles | Same as R4 | 1 candle | 1:2 or 1:3 (not clear) | – | Intraday OHLC | partly | 28 targets / 27 SL (~51%) | low |
| R6 | Avoid 8:00–9:00 IST candles | intraday | Same | 8:00–9:00 IST | No trade | – | – | Filter | Intraday OHLC | yes | 4 targets / 7 SL | medium |
| R7 | Size 5 lots on high-win-rate slot, 1 lot otherwise | other (sizing) | Same | – | – | – | – | Wednesday / 11:45 slot | Trade log | yes | Number not given | medium |
| R8 | Validate any pattern with 90 more days of backtest | other | Any | – | – | – | – | Before going live | Historical data | yes | – | high |

**C. Forecasts to track**
- None (no market forecast given). Personal claim to test: win rate of 68–72% will hold over the next 3–5 years.

**D. Your comment**
New: the useful idea is slicing a backtest by candle time and weekday, plus the "skip the European-open candle" filter.
Weakness: the samples are tiny (9 vs 3, Monday "1 target") and many slots were tested, so the best slot is likely curve-fitting. The 71.66% figure does not match the counts shown. The instrument, candle timeframe and exact entry trigger were never stated.

---

## 1. Top 10 most promising rules
1. R2 Skip the 12:30 IST European-open breakout: most lopsided result (1:12) and easy to verify.
2. R1 11:45 IST candle breakout at 1:3: best slot (9:3), but needs 90+ days of out-of-sample testing.
3. R3 Weekday filter (no Monday, focus Wednesday): simple, testable day-of-week edge.
4. R6 Avoid 8:00–9:00 IST candles: low-liquidity Asian-hour filter, easy to test.
5. R8 Validate with 90 more days: a sound guard against overfitting.
6. R4 HH-HL continuation with 1-candle SL: the base for every filter above. Define the trigger exactly before testing.
7. R5 9:30–9:40 candles: about breakeven at 1:2 (28/27), so it only has value at 1:3.
8. R7 Scale size on the best slot: only after R1–R3 are confirmed out of sample.
9. (Only 8 rules in this packet.)
10. (Only 8 rules in this packet.)

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,11:45 IST candle trend-continuation breakout,intraday,"Likely XAUUSD/forex CFD (not confirmed)","Candle TF number not given; 11:45 IST signal candle","Break of 11:45 candle in HH-HL direction (trigger not given)",1 candle beyond signal candle,Target 1:3 R:R,"HH+HL structure; skip Monday","Intraday OHLC >=90 days, IST timestamps",partly,9 targets vs 3 SL,medium
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,Skip European-open 12:30 IST candle breakout,intraday,"Likely XAUUSD/forex CFD (not confirmed)",12:30 IST candle,No trade,-,-,Filter rule,Intraday OHLC,yes,1 target vs 12 SL,high
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,"Weekday filter: no Monday (probably no Friday), full size Wednesday",intraday,"Likely XAUUSD/forex CFD (not confirmed)",Daily filter,"Trade Tue-Thu only, max size Wednesday",Same as base setup,Same as base setup,Base setup R1,Trade log by weekday,yes,"Monday 16% win rate; Wednesday ~72% (71.66%)",medium
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,"Base HH-HL trend continuation, SL 1 candle, target 1:2",intraday,"Likely XAUUSD/forex CFD (not confirmed)",Candle TF number not given,After Higher high + Higher low (trigger not given),"1 candle (examples 0.09%-0.26%)","1:2 (e.g. $20 / 0.78%)",-,Intraday OHLC,partly,"Pre-filter win rate about 50-55%",low
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,"9:30/9:35/9:40 IST candles setup",intraday,"Likely XAUUSD/forex CFD (not confirmed)","9:30, 9:35, 9:40 IST candles",Same as base,1 candle,1:2 or 1:3 (not clear),-,Intraday OHLC,partly,28 targets vs 27 SL,low
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,Avoid 8:00-9:00 IST candles,intraday,"Likely XAUUSD/forex CFD (not confirmed)","8:00, 8:15, 8:30, 8:45, 9:00 IST candles",No trade,-,-,Filter rule,Intraday OHLC,yes,4 targets vs 7 SL,medium
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,"5 lots on high-win-rate slot, 1 lot otherwise",other,"Likely XAUUSD/forex CFD (not confirmed)",-,-,-,-,"Wednesday / 11:45 slot",Trade log,yes,number not given,medium
Packet_2026-12-02_09,z_D7hYoGILw,How to BACKTEST on Trading View?,Validate any found pattern with 90 more days of backtest,other,Any,-,-,-,-,Before going live,Historical data,yes,-,high
```

ALL VIDEOS DONE: 1
