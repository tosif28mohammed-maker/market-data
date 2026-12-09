# Packet_2026-12-08_16 — Answer (Claude in Tosif's chat, 9 Dec 2026 night)

5 videos. Mostly teaching basics; very little new. Read in a short pass (number/method lines only).

### Video 1: The Dirty Game Of Operator - Pro Chart Analysis | Stock Learners | Cj6zMiVWD5E
Useful: NO. A story about "operator footprints" on a 5-min chart (a 1,000-point move, 306 points in 5 minutes). No repeatable rule or numbers.

### Video 2: 7 Rules For Fearless Scalper | Stock Learners | EogS4USN65g
Useful: PARTLY
A. 1) In scalping the stop is tiny, so exit immediately when the trade does not work. 2) The first 20 minutes and the last 30 minutes of expiry day are the riskiest. 3) Fix the daily target and the daily loss in rupees (example ₹5,000). 4) Chase "linear growth", not big days.
B. R2.1: No option scalping in the first 20 min, or in the last 30 min of expiry | intraday | Bank Nifty options | Data: 1-min option prices | Testable: partly | Clarity: medium
D. Mostly psychology. The time-window rule overlaps with our own ORB/first-candle tests.

### Video 3: Option Chain Analysis explained (OI, change in OI) | Mitesh Upadhayay | Qzv2S4Hl8DU
Useful: NO (textbook). The four price-vs-OI cases (long build-up, short build-up, short covering, long unwinding) are already known to us. Example: price -56.98% while OI +5,194% = short build-up.

### Video 4: Breakout Trading Strategy (entry, stop, exit) | ASmartInvestor | Rq6Dp190Ll8
Useful: PARTLY
A. Indicators: volume, MACD, ADX, SMA 10/20/50/200. Bullish = 50-day SMA above the 200-day SMA (golden cross) on BOTH the sector index and the stock. Death cross = exit or avoid.
B. R4.1: Buy a stock only when the stock AND its sector index both have SMA50 > SMA200 | positional | Data: daily + sector index | Testable: yes (stock-only version already in auto_test; the sector filter is new) | Clarity: medium
D. Golden/death cross is old. Our auto_test gave the death-cross short only WEAK. The sector-filter idea is the only new part.

### Video 5: (title missing) | rVwP-1JNCaU
Useful: PARTLY. A weekly option-selling trade with one adjustment. Close the trade at about 2-2.25% profit on margin, instead of waiting (claim: 4% if held, 1,878 profit on day 2).
B. R5.1: Weekly Nifty short-strangle/condor: book profit at 2% of margin, adjust once when one side is threatened | options | Data: option prices | Testable: partly (our condor engine f93) | Claim: 2-4% per week on margin | Clarity: low

1. **Top**: R4.1 (sector golden-cross filter), R5.1 (2% margin profit-booking for weekly condors; check against f93), R2.1 (time windows).

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-08_16,Rq6Dp190Ll8,"Breakout Trading Strategy","Buy stock only when stock AND its sector index both have SMA50 > SMA200",positional,stocks,daily,"stock SMA50>SMA200 & sector SMA50>SMA200",number not given,"death cross",,"daily stock + sector index",yes,,medium
Packet_2026-12-08_16,rVwP-1JNCaU,"weekly option selling adjustment","Weekly Nifty strangle/condor: book profit at 2% of margin; one adjustment when a side is threatened",options,Nifty,weekly,"sell weekly OTM strangle",number not given,"2-2.25% of margin profit",,"option prices",partly,"2-4% per week on margin",low
Packet_2026-12-08_16,EogS4USN65g,"7 Rules For Fearless Scalper","No option scalping in first 20 min, or last 30 min of expiry day",intraday,BankNifty options,1min,"skip 9:15-9:35 and expiry last 30 min",,,,"1-min option prices",partly,,medium
```
ALL VIDEOS DONE: 5
