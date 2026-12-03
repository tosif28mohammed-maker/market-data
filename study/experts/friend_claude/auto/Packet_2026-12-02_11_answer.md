# Packet_2026-12-02_11 — Analysis (3 videos)

Notes on units: in Video 1 the speaker says "₹30 / ₹40 stop-loss" for Nifty. Read in context, these are **Nifty index points**, not rupees of option premium (transcript may be wrong). No video gives any forecast with a date.

---

### Video 1: The Ultimate Nifty & Stock Trading Strategy! | Booming Bulls | yKtI-VEMwC0
Useful: PARTLY (a clear ORB framework, but stop-loss sizing is discretionary and there are no statistics)

**A. Key points**
1. Strategy name: ORB (Opening Range Breakout). The speaker says it works for the Indian market only, not forex or crypto, because those markets have no real daily open.
2. Opening range = high and low of the **first 15-min candle (9:15–9:30)**, measured to the wick extremes. If a side has no wick, use the body.
3. Then switch to the **5-min chart**. A breakout counts only when a 5-min candle **closes** outside the range. A wick poking out does not count.
4. The breakout candle needs a "definitive" body. A candle with almost no body (doji-like) is skipped. Minimum body size: number not given.
5. Upside breakout: buy a Nifty call, buy futures, or buy the stock (Reliance given as an example). Downside breakout: buy a Nifty put, sell futures, or sell the stock.
6. Stop-loss goes at the breakout candle's low (long) or high (short), or at the opposite side of the range, **plus a buffer of about 3–5 points**. Example: if the candle gives 25 points, use about 28–30.
7. Stop-loss sizes used for Nifty: 29–30 points is typical. The speaker refuses 12 points and wants at least 20. When the tight stop would be 30, he adds 4–5 and uses 35. On a "tricky" day he prefers 40. He calls 50 too large ("nobody takes 50 in Nifty"). In a falling market he refers the stop to the body of the last green candle (example: 45 points, rounded down to a preferred 40).
8. Target: **1:2 R:R for experienced traders. New or losing traders should take 1:1.5, or even 1:1, to build confidence.** Example: 40-point stop, 80-point target.
9. **Maximum 2 trades per day**, taken whether the result is 2 stop-losses or 2 targets. After a stop-loss, if price closes back outside the range again, take the second trade.
10. Break-even exit: in the examples, price reached about 50% of the way toward a 1:1.5 target, then reversed, and the trade was closed at break-even. The trigger for moving the stop to break-even is not stated precisely.
11. No trade if the day's range is never broken on a closing basis. Sideways days produce losses (SL then SL).
12. Options benefit: a fast target means little theta decay and a higher delta effect. Strike and expiry: number not given.
13. Trades were also taken late in the day (example around 12:30, "second half"). A last entry time is not given.
14. Position size: "futures lot" or a quantity chosen in the broker's scalper tool. Number not given.
15. CLAIM (anecdotal backtest, random days): the common pattern is "first SL, then target" on trending days, with 1:2 often reached within about 20 minutes on good days. No win-rate or count is given.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | ORB long: 5-min close above the 9:15–9:30 high | intraday | Nifty (also futures, stocks) | 15m range, 5m trigger | Close of the first 5m candle that closes above the 9:15–9:30 high | Breakout candle low − 3–5 pts buffer, min 20 pts, typically 30, up to 40; never under 20 or above about 45–50 | 1:2 (experienced) or 1:1.5 / 1:1 (new) | Breakout candle must have a real body (size not given) | Nifty 5m OHLC, first 15m candle | yes | Trending days often go SL first, then target (no stats) | medium |
| 1.2 | ORB short: 5-min close below the 9:15–9:30 low | intraday | Nifty (also futures, stocks) | 15m range, 5m trigger | Close of the first 5m candle that closes below the 9:15–9:30 low | Breakout candle high + 3–5 pts buffer (20–40 pts), or the body of the last green candle | Same as 1.1 | Same as 1.1 | Same as 1.1 | yes | Same | medium |
| 1.3 | Max 2 ORB trades per day, re-entry after SL | intraday | Nifty | 5m | 2nd trade on a fresh 5m close outside the range after the 1st trade stopped out (either side) | as 1.1 / 1.2 | as 1.1 / 1.2 | Stop for the day after 2 trades, win or lose | 5m OHLC | yes | — | high |
| 1.4 | Breakout candle body filter | intraday | Nifty | 5m | Skip breakout candles with little or no body | — | — | Body size threshold: number not given (test e.g. body ≥ 50% of range) | 5m OHLC | partly | — | low |
| 1.5 | Fixed-point SL floor and cap for Nifty | intraday | Nifty | 5m | — | SL = structural level + 3–5 pts buffer; min 20 pts, max about 40 pts (skip the trade if more is needed?) | — | Skipping when SL > 40–50 pts is implied, not stated | 5m OHLC | partly | — | medium |
| 1.6 | Target by experience level | intraday | Nifty | 5m | — | — | 1:2 (experienced), 1:1.5 or 1:1 (new) | Compare all three in a backtest | 5m OHLC | yes | — | high |
| 1.7 | Break-even management | intraday | Nifty | 5m | — | Move to entry after a partial move (trigger number not given; examples ≈ 50% of target) | Exit at break-even if price returns | — | 5m OHLC | partly | — | low |
| 1.8 | Instrument mapping | options | Nifty options / futures / stocks | 5m | Long breakout = buy call (or long futures/stock); short breakout = buy put (or short futures/stock) | as above | as above | Strike and expiry: number not given | Option chain, 5m | partly | A fast target reduces theta loss | low |

**C. Forecasts to track**
None.

**D. Your comment**
This is standard ORB. The specific parts are: range from the 15m candle, a 5m *close* as the trigger, a 2-trades/day cap, and a 20–40 point Nifty stop band with a 3–5 point buffer. It is weak because the stop placement changes from example to example (30/35/40/45), the "body" filter is undefined, there is no time cutoff, and the "backtest" is a fast visual scroll with no counts, so it is open to hindsight bias.

---

### Video 2: 200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi | Janardhan Dhiman Official | zfY6nGZvrmY
Useful: PARTLY (a simple testable screen, but the entry, stop and target are vague and the example numbers contradict the rule)

**A. Key points**
1. Daily chart with a 200-day moving average ("200 DMA"). The type (SMA or EMA) is not stated. The screener term "DMA" usually means SMA.
2. Step 1 – Technical: find stocks that **broke above the 200 DMA from below**, or that are **taking support at the 200 DMA**.
3. Step 2 – Fundamental: **YoY revenue AND profit growth both > 20%** compared with last year. Avoid the stock if growth is < 20%.
4. Step 3 – Entry: after the breakout, **wait for a retest** (price comes back down to the 200 DMA). Enter when price **starts moving up again** from the retest.
5. Stop-loss: below the retest area ("yahan tak SL"). The exact level is not given. It is probably below the retest swing low or below the 200 DMA.
6. Target: number not given. CLAIM: "easily 1:3 or 1:4 risk-reward".
7. Screener: search Google for the "200 DMA breakout technical analysis" scan (a Chartink-style scanner). It gave about 10 stocks on the day shown.
8. Market-cap filter is **contradictory**. He says "for swing, give priority to companies with market cap below ₹5,000 cr". Then he adds the filter "market cap greater than 5,000" and gets 3 stocks above ₹5,000 cr. For short-term trading he says < ₹5,000 cr can also be considered.
9. Verify the breakout manually on the TradingView daily chart with the 200 DMA indicator.
10. Example fundamentals: revenue last year ₹6,789 cr → this year ₹7,458 cr. The speaker calls this >20% growth, but it is **only about 9.9%**. This is an error in the video, or the transcript may be wrong.
11. The entry is shown only on an "artificial chart" because the speaker says showing it on a real chart is against guidelines.
12. CLAIMS: "100% guarantee it will make you profitable"; "you will get trades with good risk-reward" ("200 trades" — transcript may be wrong). No statistics.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | 200 DMA breakout scan | swing | Indian stocks | Daily | Daily close crosses above the 200 DMA (previous close below) | — | — | Screener; MA type not given (assume SMA) | Daily OHLC, 200 SMA | yes | — | high |
| 2.2 | Fundamental growth filter | swing / investing | Indian stocks | Annual (YoY) | Only trade if YoY revenue > 20% AND YoY net profit > 20% | — | — | Avoid if either is < 20% | Annual P&L (revenue, net profit) | yes | Higher chance of hitting target | high |
| 2.3 | Retest entry after the 200 DMA breakout | swing | Indian stocks | Daily | After 2.1, wait for a pullback to the 200 DMA (touch tolerance: number not given), then enter when price turns up (e.g. close above the prior day's high — not specified) | Below the retest swing low / below the 200 DMA (exact: number not given) | Target: number not given; ≥ 1:3 R:R suggested | Must pass 2.2 | Daily OHLC, 200 SMA, fundamentals | partly | Easily 1:3 to 1:4 R:R | low |
| 2.4 | 200 DMA support bounce | swing | Indian stocks | Daily | Stock already above the 200 DMA pulls back and takes support at it, then turns up | Below the support / 200 DMA (number not given) | ≥ 1:3 R:R | Must pass 2.2 | Daily OHLC, 200 SMA | partly | — | low |
| 2.5 | Market-cap filter | swing | Indian stocks | — | Stated as priority to < ₹5,000 cr, but scan used > ₹5,000 cr | — | — | Contradictory — test both buckets | Market cap | yes | — | low |

**C. Forecasts to track**
None.

**D. Your comment**
Combining a 200 DMA reclaim with a retest entry and a >20% YoY revenue-and-profit filter is a reasonable momentum-plus-quality screen that can be tested. Weaknesses: the stop, target and retest definition are not given. The worked example (+9.9%) fails the speaker's own 20% rule. The market-cap guidance contradicts itself. The "100% guarantee" claim is not credible.

---

### Video 3: Easiest Intraday Strategy || Fully Backtested || Honest Review | TradBuilder | zqr_tq5_Pfc
Useful: YES (fully mechanical rules with exact times, prices and claimed statistics)

**A. Key points**
1. Nifty, **15-min chart**, short-only setup.
2. Condition 1: the **9:15 candle (first 15m) must be red** (close < open). Mark its high and low.
3. Condition 2: the **very next candle (9:30) must close below the 9:15 candle's low**. There is no waiting for a 2nd, 3rd or 4th candle; only the immediate next candle counts.
4. Entry: **short at the close of the 9:30 candle, i.e. 9:45 AM** (entry time is always the same).
5. Stop-loss: the **9:15 candle's high, on a closing basis**. If any 15m candle **closes above** the first candle's high, exit at that candle's close.
6. Exit: otherwise **hold until exactly 3:00 PM** (close of the 2:45 candle).
7. Option version: **sell the ATM / nearest strike call** at entry, closest to the entry price, 1 lot (naked). Margin is about **₹1.8–2.0 lakh**. Hedged version: buy a deep-OTM call (strike number not given). Margin drops to about **₹80–90k** and the average profit drops from about ₹450 to about ₹410.
8. Logic: two consecutive red candles making lower lows signal a higher probability of further fall.
9. Worked examples (Nifty spot):
   - 20 Jan: entry 25,467; SL level 25,583; exit 25,311 at 3:00 PM; **+0.62%**; strike sold 25,450.
   - Example 2: entry 24,187; exit 23,872 at 3:00 PM; **+1.32%**; strike 24,200; **+₹6,165** per lot.
   - Largest loss: entry 24,139; SL hit on the 2:15 candle close (2:30 PM) at 24,327; **−0.77%**; strike 24,150; **−₹9,087**.
   - "Highest positive": entry 23,576; exit 23,373; **+0.87%**; strike 23,600; **+₹5,287**. This is smaller than the +1.32% example, so the label or the transcript may be wrong.
10. CLAIMED STATS: "250+ days" of data, also described as "8 months". **27 trades, 17 wins, 10 losses (≈63% win rate). Average P&L +0.07% per trade** on the index (transcript may be wrong). **Average ₹557 per lot** on options, about **₹450 net** of brokerage and taxes.
11. CLAIM: about ₹400 on ₹80,000 capital (hedged) = **"0.5% average every day"**.
12. The speaker invites viewers to add indicators or patterns to improve it.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Red-red open short | intraday | Nifty | 15m | Short at the 9:30 candle close (9:45 AM) | Any 15m close above the 9:15 high → exit at that close | 3:00 PM (2:45 candle close) | 9:15 candle red AND 9:30 candle close < 9:15 low | Nifty 15m OHLC | yes | 27 trades / 8 months, 17W 10L (63%), avg +0.07% | high |
| 3.2 | Option execution: sell ATM call | options | Nifty weekly options | 15m | Sell 1 lot of the strike nearest the entry price, call side, at 9:45 | Same trigger as 3.1 (underlying close above the 9:15 high) | 3:00 PM | Same as 3.1; expiry not given (assume nearest weekly) | Option prices at 9:45 and the exit time, 15m spot | yes | Avg ₹557/lot gross, ≈₹450 net; margin ≈₹1.8–2.0 L | high |
| 3.3 | Hedged spread version | options | Nifty options | 15m | As 3.2 plus buy a deep-OTM call (strike distance: number not given) | as 3.1 | 3:00 PM | — | Option chain | partly | Margin ≈₹80–90k, avg ≈₹410/lot, "0.5%/day" | medium |
| 3.4 | Closing-basis stop on the first candle's high | intraday | Nifty | 15m | — | Exit only on a 15m close above the 9:15 high (not an intrabar touch) | — | Compare with an intrabar stop | 15m OHLC | yes | Max loss example −0.77% | high |
| 3.5 | Time-based exit at 3:00 PM | intraday | Nifty | 15m | — | — | Close at 3:00 PM if SL not hit | — | 15m OHLC | yes | — | high |

**C. Forecasts to track**
None.

**D. Your comment**
Fully mechanical, with fixed times and a closing-basis stop. It is the easiest rule in this packet to backtest exactly. Weaknesses: the sample is tiny (27 trades). "250 days" and "8 months" don't match (8 months ≈ 165 sessions). An average of +0.07% is thin after slippage. The "0.5% every day" claim is really per *trade*, and trades occur only about 3–4 times a month. The worst loss (−₹9,087) is larger than the best win shown, so check the payoff skew.

---

## 1. Top 10 most promising rules

1. **3.1 Red-red open short (Nifty 15m)** — fully mechanical, exact times, claimed 63% win rate; verify on 2+ years.
2. **3.2 Sell ATM call on the 3.1 signal** — theta adds edge to a small directional move; claimed ₹450 net per lot per trade.
3. **3.4 Closing-basis stop above the first-candle high** — compare with an intrabar stop to see whether it avoids wick stop-outs.
4. **1.1 / 1.2 ORB: 15m range, 5m close breakout** — classic edge on Nifty trend days; simple to code both directions.
5. **1.3 Max 2 trades/day with re-entry after SL** — tests the claim that the "first SL, then target" pattern pays off.
6. **3.3 Hedged spread version** — halves margin at about 10% less profit; worth checking return on margin.
7. **2.2 YoY revenue and profit > 20% filter** — clear numeric quality filter that can be added to any swing scan.
8. **2.1 + 2.3 200 DMA breakout then retest entry** — momentum reclaim with a defined pullback; needs a retest tolerance to be set.
9. **1.6 Target 1:1 vs 1:1.5 vs 1:2 on ORB** — direct comparison of the speaker's experience-based targets.
10. **1.5 Nifty SL band 20–40 pts with a 3–5 pt buffer** — tests whether wider buffered stops beat tight ones on ORB.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","ORB long: 5m close above 9:15-9:30 high",intraday,"Nifty (also futures, stocks)","15m range, 5m trigger","Close of first 5m candle closing above first 15m candle high","Breakout candle low minus 3-5 pt buffer; min 20 pts, typical 30, up to 40","1:2 (experienced) or 1:1.5/1:1 (new)","Breakout candle must have a real body (size not given)","Nifty 5m OHLC, first 15m candle",yes,"Trending days often SL first then target (no stats)",medium
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","ORB short: 5m close below 9:15-9:30 low",intraday,"Nifty (also futures, stocks)","15m range, 5m trigger","Close of first 5m candle closing below first 15m candle low","Breakout candle high plus 3-5 pt buffer (20-40 pts) or body of last green candle","1:2 (experienced) or 1:1.5/1:1 (new)","Breakout candle must have a real body (size not given)","Nifty 5m OHLC, first 15m candle",yes,"Same as long",medium
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Max 2 ORB trades per day with re-entry after SL",intraday,Nifty,5m,"2nd trade on fresh 5m close outside range after 1st trade stopped out","As ORB rule","As ORB rule","Stop for the day after 2 trades win or lose",Nifty 5m OHLC,yes,,high
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Breakout candle body filter",intraday,Nifty,5m,"Skip breakout candles with little or no body",,,"Body threshold number not given",Nifty 5m OHLC,partly,,low
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Nifty SL band 20-40 pts with 3-5 pt buffer",intraday,Nifty,5m,,"Structural level plus 3-5 pts; min 20, max about 40 pts (50 too big)",,"Skip trade if SL needs more than ~40-50 implied not stated",Nifty 5m OHLC,partly,,medium
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Target by experience level",intraday,Nifty,5m,,,"1:2 experienced; 1:1.5 or 1:1 new traders","Compare all three",Nifty 5m OHLC,yes,,high
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Break-even management",intraday,Nifty,5m,,"Move SL to entry after partial move (trigger number not given; examples ~50% of target)","Exit at break-even if price returns",,Nifty 5m OHLC,partly,,low
Packet_2026-12-02_11,yKtI-VEMwC0,"The Ultimate Nifty & Stock Trading Strategy!","Instrument mapping for ORB",options,"Nifty options/futures/stocks",5m,"Up breakout buy call or long; down breakout buy put or short","As ORB rule","As ORB rule","Strike and expiry number not given","Option chain, 5m OHLC",partly,"Fast target reduces theta loss",low
Packet_2026-12-02_11,zfY6nGZvrmY,"200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi","200 DMA breakout scan",swing,Indian stocks,Daily,"Daily close crosses above 200 DMA (prev close below)",,,"MA type not given (assume SMA)","Daily OHLC, 200 SMA",yes,,high
Packet_2026-12-02_11,zfY6nGZvrmY,"200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi","YoY revenue and profit growth > 20% filter",swing,Indian stocks,Annual,"Only trade if YoY revenue > 20% AND YoY net profit > 20%",,,"Avoid if either below 20%","Annual revenue, net profit",yes,"Higher chance of hitting target",high
Packet_2026-12-02_11,zfY6nGZvrmY,"200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi","Retest entry after 200 DMA breakout",swing,Indian stocks,Daily,"After breakout wait for pullback to 200 DMA then enter when price turns up (tolerance number not given)","Below retest swing low / below 200 DMA (number not given)","Target number not given; at least 1:3 R:R suggested","Must pass >20% growth filter","Daily OHLC, 200 SMA, fundamentals",partly,"Easily 1:3 to 1:4 R:R; 100% guarantee (not credible)",low
Packet_2026-12-02_11,zfY6nGZvrmY,"200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi","200 DMA support bounce",swing,Indian stocks,Daily,"Stock above 200 DMA pulls back to it and turns up","Below support / 200 DMA (number not given)","At least 1:3 R:R","Must pass >20% growth filter","Daily OHLC, 200 SMA",partly,,low
Packet_2026-12-02_11,zfY6nGZvrmY,"200 Moving Average Breakout Swing Trading Strategy | 200 MA Strategy in Hindi","Market cap filter 5000 cr",swing,Indian stocks,,"Stated priority < 5000 cr but scan used > 5000 cr",,,"Contradictory - test both buckets",Market cap,yes,,low
Packet_2026-12-02_11,zqr_tq5_Pfc,"Easiest Intraday Strategy || Fully Backtested || Honest Review","Red-red open short",intraday,Nifty,15m,"Short at 9:30 candle close (9:45 AM)","Any 15m close above 9:15 candle high -> exit at that close","3:00 PM (2:45 candle close)","9:15 candle red AND 9:30 candle closes below 9:15 low",Nifty 15m OHLC,yes,"27 trades in 8 months (250+ days claimed), 17W/10L ~63%, avg +0.07%",high
Packet_2026-12-02_11,zqr_tq5_Pfc,"Easiest Intraday Strategy || Fully Backtested || Honest Review","Sell ATM call on red-red signal",options,Nifty options,15m,"Sell 1 lot nearest-strike call at 9:45","Underlying 15m close above 9:15 high","3:00 PM","Expiry not given (assume nearest weekly)","Option prices at entry/exit, 15m spot",yes,"Avg Rs 557/lot gross, ~Rs 450 net; margin ~Rs 1.8-2.0 lakh",high
Packet_2026-12-02_11,zqr_tq5_Pfc,"Easiest Intraday Strategy || Fully Backtested || Honest Review","Hedged call spread version",options,Nifty options,15m,"Sell ATM call + buy deep OTM call (distance number not given)","Underlying 15m close above 9:15 high","3:00 PM",,Option chain,partly,"Margin ~Rs 80-90k, avg ~Rs 410/lot, 0.5% per day claimed (actually per trade)",medium
Packet_2026-12-02_11,zqr_tq5_Pfc,"Easiest Intraday Strategy || Fully Backtested || Honest Review","Closing-basis stop on first-candle high",intraday,Nifty,15m,,"Exit only on 15m close above 9:15 high (not intrabar)",,"Compare vs intrabar stop",Nifty 15m OHLC,yes,"Worst loss example -0.77% (-Rs 9087 per lot)",high
Packet_2026-12-02_11,zqr_tq5_Pfc,"Easiest Intraday Strategy || Fully Backtested || Honest Review","Time exit at 3:00 PM",intraday,Nifty,15m,,,"Close at 3:00 PM if SL not hit",,Nifty 15m OHLC,yes,,high
```

ALL VIDEOS DONE: 3
