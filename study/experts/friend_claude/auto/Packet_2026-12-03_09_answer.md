# Packet_2026-12-03_09 — Analysis (11 videos)

Notes: All times are IST unless stated. "R" = risk unit (entry-to-stop distance). Numbers marked "(transcript may be wrong)" are written as heard. Anything the speaker did not give is written as "number not given". Where I worked a value out from the speaker's own numbers, it is marked "(derived)".

---

### Video 1: How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples) | Umar Punjabi | m_xfJNbi6_Y
Useful: YES

**A. Key points**
1. Market: Forex, EURUSD. Session boxes are drawn for the Asia, London and New York sessions.
2. Pair selection: a pair that has only consolidated on the daily chart for the last 6 months is called "stable and predictable" (claim).
3. Core setup: wait for the Asia session to close → mark the Asia high/low → check for nearby support/resistance → wait for price to sweep the Asia high (or low) → on 5m, wait for a break of structure (BOS) against the sweep → enter. Context is checked on 15m and entry is taken on 5m.
4. Stop goes above the high of the sweep/entry candle (or above the swing high if that is too far). Target is a fixed 1:2 R.
5. Risk is 2% per trade. Example: a $2,000 risk (sized at 10–50 lots, depending on SL distance) with a $4,000 target, which implies about a $100k account (derived).
6. Entry window: between the Asia close and the London open. The trade is held until 3:00–4:00 at most (timezone not given).
7. Re-entry is allowed only after a valid entry's SL is hit following a valid sweep. Max 2 entries per day.
8. Management: if support/resistance appears before the target, move the SL to breakeven or book half.
9. Filter found during the backtest: when the Asia session is very sideways or tightly consolidated, the setup loses. The speaker says skipping it would have saved 3–4 losses per month and added about $4,000 over the test.
10. Variants: (a) if a level has been tested 2–3 times, take an "impulse" entry without waiting for the candle to close; (b) use a bearish engulfing candle as the entry trigger, which gives more trades and a slightly lower win rate (claim).
11. Bias: if the 4H low breaks (lower-high, lower-low structure), switch the bias to bearish and go back to 5m for entries.
12. Claimed backtest from January to the first week of March: 22 trades, 68.2% win rate, +38.5% return. Expectation is about 10%/month, a 70% win rate and about 40% in 3 months. Average time for the target to hit is about 1.5 hours; 2–2.5 hours without a hit means the trade is "against the data".
13. Backtest any strategy on at least 1 year of data.
14. Journal each trade within 5 minutes of exit, for 20 trades. A line reads "standardise position size to 0.5" (unit unclear; transcript may be wrong).

**B. Rules**
- **R1.1 Asia-range sweep + 5m BOS reversal** | Type: intraday | Market: Forex EURUSD | TF: session boxes, 15m context, 5m entry | Entry: after the Asia session closes, price sweeps the Asia high (short) or low (long); enter on the 5m candle that breaks structure the opposite way | Stop: above the sweep/entry candle high (below its low for longs) | Exit: target 1:2 R; time exit by 3–4 PM (timezone not given) | Conditions: entry between Asia close and London open; check nearby S/R; follow the 4H bias | Data: EURUSD 5m OHLC with session times | Testable: yes | Claim: 22 trades, 68.2% WR, +38.5% (Jan to early Mar); ~10%/month; target in ~1.5h | Clarity: medium
- **R1.2 Fixed 2% risk sizing** | Type: other (position size) | Market: Forex | TF: per trade | Entry: n/a | Stop: lots sized so that the SL equals 2% of equity | Exit: target = 4% (1:2) | Conditions: none | Data: account equity, SL distance | Testable: yes | Claim: none | Clarity: high
- **R1.3 Re-entry rule** | Type: intraday | Market: EURUSD | TF: 5m | Entry: re-enter only if a valid entry's SL is hit after a valid sweep and a new BOS forms | Stop: above the new high | Exit: 1:2 R | Conditions: max 2 entries per day | Data: 5m OHLC | Testable: yes | Claim: none | Clarity: medium
- **R1.4 Skip a tight Asia range** | Type: intraday filter | Market: EURUSD | TF: Asia session | Entry: skip the setup when the Asia session is "very sideways" | Stop: n/a | Exit: n/a | Conditions: range threshold not given (to test: Asia range below its X-day median) | Data: Asia session range history | Testable: partly | Claim: avoids 3–4 losses per month | Clarity: low
- **R1.5 Breakeven/half-book at S/R** | Type: intraday | Market: EURUSD | TF: 5m | Entry: n/a | Stop: move to breakeven when S/R sits in the path to the target | Exit: book 50% at that S/R | Conditions: S/R definition not given | Data: 5m OHLC, S/R levels | Testable: partly | Claim: none | Clarity: medium
- **R1.6 Impulse entry at a multi-tested level** | Type: intraday | Market: EURUSD | TF: 5m | Entry: if the level was tested 2–3 times, enter on the touch without waiting for the candle close | Stop: above the high | Exit: 1:2 R | Conditions: none | Data: 5m OHLC | Testable: partly | Claim: none | Clarity: low
- **R1.7 4H structure bias switch** | Type: swing filter | Market: EURUSD | TF: 4H | Entry: if the last 4H swing low breaks, take shorts only (and the mirror for longs) | Stop: n/a | Exit: n/a | Conditions: swing definition not given | Data: 4H OHLC | Testable: partly | Claim: none | Clarity: medium
- **R1.8 Bearish-engulfing trigger variant** | Type: intraday | Market: EURUSD | TF: 5m | Entry: after a sweep of the Asia high, short on a bearish engulfing candle instead of a BOS | Stop: above the engulfing high | Exit: 1:2 R | Conditions: same session window | Data: 5m OHLC | Testable: yes | Claim: more trades, slightly lower WR | Clarity: medium
- **R1.9 Pair selection by daily consolidation** | Type: other (instrument selection) | Market: Forex | TF: daily | Entry: prefer pairs that have stayed in a daily range for the last 6 months | Stop: n/a | Exit: n/a | Conditions: range definition not given | Data: daily OHLC | Testable: partly | Claim: "more predictable" | Clarity: low

**C. Forecasts to track:** None (only a motivational "you'll be profitable in 2026").

**D. Comment:** This is a standard ICT-style Asia-range liquidity sweep and is well specified apart from the timezone of the time exit. The 38.5% from 22 trades is about consistent with 15 wins × 4% − 7 losses × 2% (= +46% before breakevens). The 3-month sample is too small, and the "sideways Asia" filter was found on that same sample, which is curve-fitting. Test it on 1–3 years out of sample.

---

### Video 2: Master 5:30 Pm Trading Strategy in 10 Minutes | Trading for Beginners | Trading Strategies | Neeraj joshi | n2eHieivtXw
Useful: YES

**A. Key points**
1. Mark the 2H candle from 17:30 to 19:30 IST, which covers the New York session open (17:30 IST) and the NYSE open (19:00 IST in US summer). In US winter, use 18:30–20:30 IST.
2. After 19:30, switch to 5m and wait for a false breakout: a candle closes above the 2H high and the next candle closes back inside → short. A candle closes below the 2H low and the next closes back inside → long.
3. The SL goes slightly beyond the swing high/low of the false break. Target is 1:2 R.
4. The instrument is not named. The promoted exchange (Delta Exchange) is a crypto derivatives venue, so this is probably BTC/crypto (not confirmed).
5. Claimed one-month log: targets on the 2nd, 3rd, 8th, 12th, 13th, 16th, 21st, 22nd, 23rd and 30th (10 wins); SL on the 19th and 29th (2 losses); about 12 days with no entry. The speaker calls the win rate ">50%", but on trades taken it is 10/12 = 83% (derived).
6. Claim: at 4% risk per trade the result was ₹48,000 and capital grew 1.5×. This does not reconcile: 10×2R − 2×1R = 18R = +72% at 4% risk (transcript may be wrong).

**B. Rules**
- **R2.1 NY-open 2H range false breakout** | Type: intraday | Market: crypto (likely; instrument not named) | TF: 2H range, 5m entry | Entry: after 19:30 IST, a 5m candle closes outside the 17:30–19:30 range and the NEXT candle closes back inside → trade back toward the range | Stop: slightly beyond the swing high/low of the false break (buffer not given) | Exit: 1:2 R | Conditions: 18:30–20:30 IST in US winter (DST shift); first signal only? (not given); last entry time not given | Data: 5m OHLC, DST calendar | Testable: yes | Claim: 10 wins, 2 losses, 12 no-trade days in one month; "1.5× in a month at 4% risk" | Clarity: high

**C. Forecasts to track:** None.

**D. Comment:** It is fully mechanical and easy to backtest, and the DST adjustment is a useful detail. The weaknesses are a one-month sample, an unnamed instrument, and the stated P&L not matching the listed wins and losses. 4% risk per trade is very aggressive. It is worth testing on BTC and on Nifty-correlated assets as well.

---

### Video 3: (title not given) | (channel not given) | oSNjs5gDEqE
Useful: PARTLY

**A. Key points**
1. A Nifty call ratio spread (1 long : 2 short), the mirror of an earlier put ratio spread, built for a day when the market could gap up 700–800 points.
2. Short calls: the premium chosen is ₹100 or slightly more. 2 lots were sold at ₹108 each. Long: 1 lot of the 24,100 CE at ₹190.
3. The short strike is not stated. From the stated breakeven it works out to about 24,500 (derived: net credit = 2×108 − 190 = 26 pts; upper BE = 2K − 24,100 + 26 = 24,926 → K ≈ 24,500).
4. Claim: safe up to 24,926, i.e. +8.7% from the current level (transcript may be wrong). There is about 1,400–1,500 points of cushion because premiums were rich.
5. Credit of ₹2,814 on about ₹1 lakh margin ≈ 2–2.5% return.
6. Expiries mentioned: 20 April and 28 April. Theta decay is fastest in the last 1–1.5 weeks.
7. Option premiums are higher when VIX is high, so ratio spreads pay more then.
8. Adjustment: when the long call rose sharply (24,200 CE bought at 165 → 359), book it and buy a higher strike (24,300 CE). (The long strike is stated as 24,100 earlier and 24,200 here; transcript may be wrong.)
9. An adjustment is planned "if it goes above ₹500" while the loss was about ₹1,500 (exact trigger unclear; transcript may be wrong).
10. Exit at about 1.9–2% profit on margin. The speaker says a seller should "never leave 2% on the table", and 3–4 lots out of "89 lots" (transcript may be wrong) can be booked early.

**B. Rules**
- **R3.1 Call ratio spread 1×2 for credit** | Type: options | Market: Nifty | TF: positional, 1–3 weeks to expiry | Entry: buy 1 call (24,100 @190), sell 2 higher calls with premium ≥ ₹100 (2 @108; strike not given, ~24,500 derived) for a net credit | Stop: adjust if loss > ₹500 (unclear; transcript may be wrong); no hard SL given | Exit: square off 100% at ~1.9–2% profit on margin | Conditions: prefer high VIX (level not given) | Data: Nifty option chain history, VIX | Testable: partly | Claim: safe to 24,926 (+8.7%); credit ₹2,814 ≈ 2–2.5% of ₹1L margin | Clarity: medium
- **R3.2 Roll the long call up after a big gain** | Type: options | Market: Nifty | TF: positional | Entry: when the long call has roughly doubled (165→359), sell it and buy the next strike up (24,200→24,300) | Stop: n/a | Exit: n/a | Conditions: trigger multiple not given | Data: option prices | Testable: partly | Claim: none | Clarity: low
- **R3.3 Seller profit-booking at ~2% of margin** | Type: options | Market: Nifty | TF: positional | Entry: n/a | Stop: n/a | Exit: close the full position when open profit ≥ ~2% of margin used; partial lots can be booked earlier | Conditions: none | Data: margin, P&L series | Testable: yes | Claim: none | Clarity: medium
- **R3.4 Sell premium in high VIX and in the last 1–1.5 weeks** | Type: options | Market: Nifty | TF: monthly expiry cycle | Entry: open short-premium structures when VIX is elevated (threshold not given) | Stop: n/a | Exit: n/a | Conditions: theta fastest in the last 1–1.5 weeks | Data: VIX, option chain | Testable: partly | Claim: higher premiums mean more cushion | Clarity: medium

**C. Forecasts to track:** None.

**D. Comment:** The 1×2 call ratio has unlimited upside risk above the breakeven. The "safe" label only holds while Nifty stays below about 24,926, and a 700–800 point gap day is exactly the tail risk. Strike and stop details are inconsistent in the transcript, so treat this as an idea, not a rule set.

---

### Video 4: I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying | Fearless Trader Shivam | p-6BDQWo5tY
Useful: YES

**A. Key points**
1. Only Nifty 50 and Sensex still have weekly expiries. Their behaviour is the same, so either can be traded.
2. Day sections: opening session (from 9:15), mid-session, and closing session (to 15:30). Only the opening session is traded; the speaker says the expiry-day closing session is dead now.
3. Screen time is 9:15 to 11:30/12:00 at most. Do not sit at the chart after 12:00–12:30.
4. Timeframe: 5m chart.
5. Levels drawn: previous-day high (PDH), previous-day low (PDL), previous-day close (PDC), and a secondary level: a swing near the close that is away from the high and low.
6. Three things can happen at a level: reversal, continuation (break and retest), or nothing (chop).
7. Reversal: price goes below the level, then a candle closes back above it → enter when that candle's high breaks. Safer: wait for the high of the red candle to break.
8. Continuation: a level breaks, then price retests it, corrects or goes sideways → enter either on the break of the post-breakout high OR when a candle closes above 50% of the pullback. A direct break with no retest is ignored.
9. Gap-up/gap-down openings give the most opportunity.
10. If the daily chart is trending (breakout, big candles), you can take a larger quantity or trade more aggressively. The setup still takes priority even without a trend.
11. When levels sit very close together (e.g., PDH ≈ PDC) and price opens between them and chops, don't keep firing; reduce trades.
12. "90% won't go in your favour" is mentioned (context unclear; transcript may be wrong).

**B. Rules**
- **R4.1 PD-level sweep-and-reclaim reversal** | Type: intraday options buying | Market: Nifty/Sensex | TF: 5m | Entry: price trades through PDH/PDL/PDC/near-close swing, then a 5m candle closes back on the original side → buy the option when that candle's high (low for shorts) breaks; conservative version: wait for the opposite-colour candle's high/low to break | Stop: number not given (logical: beyond the sweep extreme) | Exit: number not given | Conditions: 9:15–12:00 only | Data: Nifty 5m OHLC, previous-day H/L/C | Testable: partly | Claim: none | Clarity: medium
- **R4.2 PD-level break-retest continuation** | Type: intraday options buying | Market: Nifty/Sensex | TF: 5m | Entry: a level breaks, then a retest/correction/sideways phase; enter on the break of the post-breakout high OR on a candle close above 50% of the pullback | Stop: number not given | Exit: number not given | Conditions: skip a direct break with no retest; 9:15–12:00 | Data: 5m OHLC, PD levels | Testable: partly | Claim: none | Clarity: medium
- **R4.3 Opening-session time filter** | Type: intraday filter | Market: Nifty/Sensex | TF: 5m | Entry: only between 9:15 and 11:30–12:00 | Stop: n/a | Exit: no positions/new entries after 12:00–12:30 | Conditions: applies on expiry days too | Data: intraday timestamps | Testable: yes | Claim: the opening gives a decent opportunity every day (constant for many years) | Clarity: high
- **R4.4 Daily-trend size-up** | Type: intraday sizing | Market: Nifty/Sensex | TF: daily + 5m | Entry: if the daily chart shows a breakout/large candles in the trade direction, increase quantity | Stop: n/a | Exit: n/a | Conditions: multiplier not given | Data: daily OHLC | Testable: partly | Claim: none | Clarity: low
- **R4.5 Clustered-level chop filter** | Type: intraday filter | Market: Nifty/Sensex | TF: 5m | Entry: if the open is between levels that are close together (e.g., PDH ≈ PDC) and price oscillates, reduce/skip trades | Stop: n/a | Exit: n/a | Conditions: distance threshold not given | Data: PD levels, open price | Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track:** None (the "2027" title is not a forecast).

**D. Comment:** The level framework (PDH/PDL/PDC plus a near-close swing) and the 50%-pullback trigger are concrete. No SL, target or strike is given, so a backtest needs assumed exits (e.g., SL beyond the sweep extreme, 1:2 R). The chop filter is sensible but needs a numeric definition.

---

### Video 5: Iron Condor Live Trade in Hindi | Market Gire To Kya Karein | Nifty Option Selling | Theta Gainers | p6Ri6prlJHE
Useful: PARTLY

**A. Key points**
1. A live Nifty iron condor entered around 15:00, two days before the video, when Nifty was at 23,200.
2. Short put ~22,750 (−1.9% derived), short call ~23,950 (+3.2% derived). Wing width is not given.
3. Size: 2 lots on ₹5 lakh capital (kept fixed during the "practice" period).
4. Management rules: take profit at 50% of credit, stop loss at 100% of credit, exit at 15 DTE ("15 DT"). Expiry: 27 October.
5. Return target is about 3%/month on margin, with about 25%/year acceptable. Do not expect 2%/day from selling.
6. After a fall, the call side was +₹11,000–11,500 and the put side −₹10,800. The credit acts as the buffer and the hedges offset each other.
7. "Margin ka 11%" is mentioned (context unclear; transcript may be wrong).

**B. Rules**
- **R5.1 Nifty iron condor 50% TP / 100% SL / 15-DTE exit** | Type: options | Market: Nifty (monthly expiry) | TF: positional | Entry: sell an OTM put and an OTM call with long wings (example: short 22,750 PE / 23,950 CE with Nifty at 23,200); entry around 15:00; entry DTE not given | Stop: close if loss = 100% of credit received | Exit: close at 50% of credit captured OR at 15 DTE, whichever comes first | Conditions: wing width and delta not given; asymmetric strikes (−1.9% / +3.2%) | Data: Nifty option chain EOD/intraday history | Testable: yes | Claim: target ~3%/month on margin; ~25%/year | Clarity: medium

**C. Forecasts to track:** None.

**D. Comment:** The 50% TP / 100% SL / time exit is a well-known, testable premium-selling framework applied to Nifty. The strike-selection method (delta or %) and wing width are missing, so the test needs a parameter sweep. The asymmetric short strikes are not explained.

---

### Video 6: Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying | Vibhor Varshney | rlaE1SruPZw
Useful: PARTLY

**A. Key points**
1. Option buyer guest: trades only on expiry days, now Nifty and Sensex (previously BankNifty when it had a weekly expiry). No trades on non-expiry days; about 4 trades a week and about 8–10 a month. About 3 trades per expiry day.
2. Max daily loss is capped at ₹20,000 (capital base not given).
3. The SL is fixed before entry. Never average. Exit by levels, not by watching P&L.
4. Minimum reward:risk for an option buyer is 1.5 because charges add up over ~50 trades; winners can run to 3–6R.
5. Expiry-day logic: an ATM premium starts the cycle at about ₹200 and decays to ~₹150 → 100 → ~₹30 on expiry day. When a ₹30 sold premium becomes ₹50–60, sellers panic and cover, which causes spikes. The buyer should "know the seller's stop-loss".
6. Most retail losses happen on big gap-up/gap-down days because people buy both calls and puts. Instead, decide buy-on-dip vs sell-on-rise after the open and buy only one side (exact method not in the transcript).
7. Option seller guest: indices only (Nifty/Sensex). No stocks, because stocks can gap ±10% and spreads widen in big gaps.
8. Overnight short positions are always fully hedged; intraday positions can be naked. Example: in 2019 during US–Iran tension, BankNifty gapped down about 1,500 points (~5%) in the first 5–10 minutes. A trade with ₹10 lakh max profit opened at a ₹45 lakh loss.
9. For directional selling, use the next expiry (heavier premium, avoids the expiry-day "gamma blast") unless running a straddle/strangle. Roll short calls down while in favour (25,000 → 24,900 → 24,800).

**B. Rules**
- **R6.1 Expiry-day-only option buying** | Type: options intraday | Market: Nifty/Sensex weekly | TF: intraday | Entry: trade option buys only on the weekly expiry day of the index traded (weekday not given); about 3 trades per expiry day | Stop: fixed before entry (size not given); daily loss cap ₹20,000 | Exit: level-based; min 1.5R | Conditions: no trades on non-expiry days | Data: expiry calendar, intraday option prices | Testable: partly | Claim: expiry-day seller panic gives buyer edge | Clarity: medium
- **R6.2 Minimum 1.5R target for option buys** | Type: options | Market: index options | TF: intraday | Entry: take the trade only if target ≥ 1.5 × SL | Stop: fixed pre-entry; no averaging | Exit: ≥1.5R; can hold to 3–6R at levels | Conditions: none | Data: option prices, charges | Testable: yes | Claim: needed to offset charges over ~50 trades | Clarity: high
- **R6.3 Expiry-day cheap-premium spike** | Type: options intraday | Market: Nifty/Sensex | TF: expiry day | Entry: buy when a cheap (~₹30) sold ATM/OTM premium starts expanding toward ₹50–60, expecting seller short-covering | Stop: number not given | Exit: number not given | Conditions: expiry day only | Data: intraday option chain on expiry days | Testable: partly | Claim: last-move spikes on expiry come from sellers exiting | Clarity: low
- **R6.4 One-sided buying on big gap days** | Type: options intraday | Market: Nifty/Sensex | TF: intraday | Entry: after a big gap, decide buy-on-dip vs sell-on-rise and buy only calls OR only puts | Stop: not given | Exit: not given | Conditions: gap size threshold not given | Data: gap size, intraday OHLC | Testable: no | Claim: most losses come on big gap days | Clarity: low
- **R6.5 Seller: indices only; hedge overnight** | Type: options | Market: Nifty/Sensex | TF: intraday/overnight | Entry: no stock options; naked shorts allowed intraday only | Stop: n/a | Exit: every overnight short must be fully hedged | Conditions: gap risk (stocks ±10%; BankNifty −1,500 pts ~5% in 2019) | Data: gap distribution | Testable: partly | Claim: overnight naked loss example 45L vs 10L max gain | Clarity: medium
- **R6.6 Directional selling in next expiry with roll-down** | Type: options | Market: Nifty | TF: multi-day | Entry: for directional shorts, sell the next weekly expiry (not the current one) | Stop: not given | Exit: roll the short strike 100 pts closer as the move continues (25,000→24,900→24,800) | Conditions: current expiry only for straddle/strangle | Data: option chain history | Testable: partly | Claim: avoids gamma blast | Clarity: medium

**C. Forecasts to track:** None.

**D. Comment:** The useful points are the 1.5R minimum, expiry-only buying, and the hedged-overnight rule backed by a real gap example. The actual gap-day entry method the podcast promised is cut from the transcript. Most of the rest is claimed P&L and generic discipline.

---

### Video 7: Volume Price Analysis (VPA) Breakout Strategy | Find Strong Breakout Trades | Dhan ⚡ | tBekOb9gYyY
Useful: PARTLY

**A. Key points**
1. Instrument: Nifty futures (current expiry) on a 5m chart; 1m can also be used.
2. Example: Nifty gapped down about 198 points. The first candle had a small open–close body.
3. The next candles moved in the gap direction with shrinking body size AND shrinking volume, so the price move was not supported by volume → a reversal was expected. A sharp recovery followed and the buy was taken above a candle after 9:35.
4. A move is trusted only when the candle body is large AND volume is large. A volume moving average is used (period not given).
5. Claim: adding volume as a filter raises win rate, success rate, profit factor and expectancy (no numbers).

**B. Rules**
- **R7.1 Gap-day volume-exhaustion reversal** | Type: intraday | Market: Nifty futures | TF: 5m | Entry: after a gap, if 2+ successive candles in the gap direction show shrinking body (|open−close|) AND falling volume, buy (or sell for a gap-up) on the break of the reversal candle's high (low) | Stop: number not given | Exit: number not given | Conditions: gap ~198 pts in the example (threshold not given); example entry after 9:35 | Data: Nifty futures 5m OHLCV | Testable: partly | Claim: volume filter raises WR/PF/expectancy | Clarity: medium
- **R7.2 Breakout needs big body + big volume** | Type: intraday filter | Market: Nifty futures/stocks | TF: 5m | Entry: take a breakout/continuation only if the breakout candle has a large body AND volume above its volume MA | Stop: number not given | Exit: number not given | Conditions: MA period and "large" thresholds not given | Data: 5m OHLCV | Testable: partly | Claim: same | Clarity: medium

**C. Forecasts to track:** None.

**D. Comment:** It is a classic Wyckoff/VPA "effort vs result" idea. Shrinking volume on a gap continuation is a reasonable exhaustion signal, but the speaker admits it is subjective. It needs numeric thresholds (e.g., body and volume each falling for 2 bars, volume < 20-bar MA) to be testable.

---

### Video 8: ना खाऊंगा, ना खाने दूँगा ! INDIA, MODI को ही खा गया | CWSJ-3924 | Sumeet Jain | Coffee With Sumeet Jain | u-jhbd-NJ-U
Useful: PARTLY (macro/policy commentary; usable only as an investing-theme caution)

**A. Key points** (speaker's figures, to verify against government/CAG data)
1. Auto PLI: the sales target was ₹2 lakh crore; actual is about 23–24% of target (heard "500 crore", transcript may be wrong), i.e. a 77% miss. The investment target is heard as "400 crore" (transcript may be wrong).
2. Only 10–20% of the promised jobs were created.
3. Only 19% of the budget was disbursed; the speaker says the "remaining 89%" is unspent, which does not add up (should be 81%; transcript may be wrong).
4. A PLI payout requires more than 50% genuine domestic value addition. Only 13% of EVs made in India qualify. Over 60% of parts in the probed companies' EVs are imported.
5. Battery, rare-earth magnets, motors, chips and power electronics make up 60–70% of an EV's cost. Making them in India would cost 61% more than China, and Chinese goods stay cheaper even with a 100% duty.
6. 88% of PLI money paid so far went to 4 industries, mainly mobile phones (Apple/Samsung contract assemblers doing "screwdriver" work). Less than 1% of the budget reached some other schemes.
7. Allegation: Rajesh Exports was given a PLI licence and the speaker alleges a ₹147 crore irregularity with SEBI action. Others are alleged to show 115% of target to claim subsidy.
8. Even if ₹80,000 crore is claimed under auto PLI, 64% of the target is still missed.

**B. Rules**
- **R8.1 Discount PLI-driven growth narratives** | Type: investing | Market: Indian equities (auto/EV/electronics) | TF: long term | Entry: do not pay up for "PLI beneficiary" stories; check actual PLI receipts and domestic value add in annual reports | Stop: n/a | Exit: n/a | Conditions: high import content in EVs (60%+ parts imported; 60–70% cost in imported components) | Data: company filings, PLI disbursal data | Testable: partly | Claim: auto PLI ~23–24% of sales target; 19% budget disbursed | Clarity: low
- **R8.2 Governance red flag on subsidy probes** | Type: investing | Market: Indian equities | TF: long term | Entry: avoid/exit companies named in PLI irregularity or SEBI probes | Stop: n/a | Exit: on probe news | Conditions: e.g., the allegation against Rajesh Exports (₹147 cr, per speaker) | Data: SEBI orders, news | Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track:** None explicit.

**D. Comment:** This is opinionated political commentary with several internally inconsistent numbers (19% vs 89%, ₹500 cr vs 23%). Use it only as a prompt to verify PLI disbursal data before buying PLI-theme stocks. Do not trade on it directly.

---

### Video 9: Simple 9:30 AM Nifty Option Buying Strategy for Beginners and Busy Professionals | A&A Trading Blog | uvut8SRcFGY
Useful: YES

**A. Key points**
1. Only 30 minutes are needed: entry around 9:30, closed by 10:00 at most. Only the premium chart is used, with no index chart.
2. At exactly 9:25 (not 9:15 or 9:20), open the Nifty current-week option chain and note the ATM strike (example: spot 24,485 → ATM 24,500).
3. Pick the call strike and the put strike whose premium is closest to ₹180. These are usually ITM (example: 24,350 CE ≈ 180; 24,650 PE @172). Put both on a watchlist.
4. Around 9:30, whichever of the two first breaks and sustains above ₹180 is bought (fill ~180–182).
5. SL ₹160 (20 pts). Minimum target ₹220 (40 pts), so 1:2. Fast days can reach 260–280 (bonus).
6. Beginners: if neither SL nor target is hit by 9:45, exit at market.
7. Experienced: at 9:45 if neither is hit, move the SL to cost (₹180) and hold until 10:00.
8. Why ITM ~₹180: higher delta. Claim: Nifty +10 pts → premium +7–8 pts.
9. Claimed success rate is 70–75% (from a friend's data and the speaker's own backtest). Most winners hit by 9:45.

**B. Rules**
- **R9.1 9:30 ₹180 ITM premium breakout** | Type: options intraday | Market: Nifty weekly options (current expiry) | TF: 1m–5m premium chart | Entry: at 9:25 select the CE and PE with premium closest to ₹180; buy the first one to break and sustain above ₹180 near 9:30 | Stop: ₹160 (−20 pts) | Exit: ₹220 (+40 pts) target; time exit at 9:45 at market if neither is hit | Conditions: entry around 9:30 only; "sustain" not defined | Data: 1m option premium history for the strikes near ATM | Testable: yes | Claim: 70–75% success; Nifty +10 → premium +7–8 | Clarity: high
- **R9.2 9:45 breakeven trail variant** | Type: options intraday | Market: Nifty weekly options | TF: 1m | Entry: same as R9.1 | Stop: at 9:45, if neither SL nor target is hit, move the SL to the entry price (₹180) | Exit: ₹220 target or exit at 10:00 at the latest | Conditions: "for experienced traders" | Data: 1m option premiums | Testable: yes | Claim: makes the trade risk-free after 9:45 | Clarity: high

**C. Forecasts to track:** None.

**D. Comment:** This is the most mechanical rule in the packet and is easy to backtest. Weakness: a fixed ₹180 is not always ITM. Early in the expiry week, ATM premiums can exceed ₹180, so the "₹180 strike" becomes OTM with lower delta. A fixed 20-pt SL also ignores VIX. Test by day-to-expiry and VIX bucket. The 70–75% claim is second-hand.

---

### Video 10: Nifty Intraday Weekly Option Selling | Options Trading Strategy | Weekly Expiry Option Selling | IBBM Academy | viacnKkpylg
Useful: YES

**A. Key points**
1. One trade per day, screen time only at 9:30. Intraday (MIS).
2. Gap definition: compare Nifty's price at 9:30 today with the previous day's 3:15 price (the close of the 15:00–15:15 candle). Below = gap-down day; above = gap-up day.
3. Gap-down → sell a call. Gap-up → sell a put.
4. Premium must be between ₹30 and ₹42. The strike must be about 1–1.5% from spot (~300–400 Nifty pts). Use the weekly option of the current week; if the conditions can't be met there, use next week (never further).
5. SL: 18 points on screen (18–18.5); the backtest assumes an average 19-pt loss to include slippage.
6. Exit: either the SL is hit or the position is squared off at 3:15. No target.
7. Examples: 1 Aug 2025: spot heard "2468" (~24,680) → sold call heard "2550" (~350 pts away, probably 25,050; transcript may be wrong) @37.1 → SL hit (−19). 4 Aug: prev 3:15 = 24,543, 9:30 ≈ 2460x → gap-up → sold put heard "240 50" (transcript may be wrong) @37.8. 6 Aug: gap-down → sold call @42.
8. Claimed backtest from 1 Aug 2025 for 12 months: "very good consistency every month". Monthly values heard as "3, 3, 1, 3, 3, 4, 2, 3, 1, 5" (units presumably %; transcript may be wrong).

**B. Rules**
- **R10.1 9:30 gap-direction OTM option sell** | Type: options intraday | Market: Nifty weekly options | TF: intraday | Entry: at 9:30, if Nifty < prev-day 15:15 price → sell a CE; if > → sell a PE; premium ₹30–42, strike 1–1.5% OTM from spot, current-week expiry (else next week) | Stop: 18 pts above the entry premium (avg 19 incl. slippage) | Exit: square off at 15:15 if the SL is not hit; no target | Conditions: one trade per day; MIS | Data: Nifty spot 15m/1m, intraday option premiums | Testable: yes | Claim: 12 months from 1 Aug 2025 profitable every month; monthly ~1–5% (heard) | Clarity: high

**C. Forecasts to track:** None.

**D. Comment:** It is fully rule-based and the speaker says the trade-by-trade data is published, so it can be verified. The logic sells in the gap direction (continuation bias). The SL of 18 on a ~37 premium (~50%) against a max gain of ~37 needs a win rate above ~33% after costs. Gap/expiry-day gamma risk is not addressed. "Gap" here is any difference at all, with no size threshold.

---

### Video 11: Intraday Options Selling Gave 2X Returns in 1 Year — Real Backtest Data | Lemonn | wMCR20CWeUM
Useful: YES

**A. Key points**
1. Nifty, current weekly expiry only (no monthly, no next week), for maximum theta. Fully intraday and 100% rule-based. Margin is ₹2–2.5 lakh.
2. Phase 1: at 9:16, short the OTM2 call and the OTM2 put (2 strikes from ATM; example ATM 24,000 → 24,100 CE and 23,900 PE).
3. SL is 50% of each leg's own premium, per leg, not on the combined premium. The speaker says "50% of ₹100 = ₹10", which is wrong; it should be ₹50, i.e. SL at ₹150 (transcript may be wrong).
4. If one leg's SL hits and the other is in profit, that is fine; keep the other leg. If both SLs hit, do nothing more.
5. Phase 1 exit: all positions at 13:30 ("130"). "2:15" is also heard earlier (transcript may be wrong).
6. Phase 2: take a 5-minute break, then at 13:35 short the ATM call and ATM put (straddle) with the same 50% per-leg SL. Exit everything at a time heard as "25", probably 15:25 (transcript may be wrong).
7. Claimed backtest: max drawdown 13.41%, yearly return above 100% ("2×"), 61% winning and 38% losing.

**B. Rules**
- **R11.1 9:16 OTM2 short strangle with per-leg 50% SL** | Type: options intraday | Market: Nifty weekly (current expiry) | TF: intraday | Entry: 9:16, sell the CE and PE 2 strikes OTM from ATM | Stop: each leg individually at entry premium × 1.5 | Exit: all open legs at 13:30 (also heard 14:15) | Conditions: current-week expiry only; no combined SL | Data: 1m Nifty option premiums | Testable: yes | Claim: MDD 13.41%; >100%/yr; 61% WR | Clarity: medium
- **R11.2 13:35 ATM short straddle with per-leg 50% SL** | Type: options intraday | Market: Nifty weekly (current expiry) | TF: intraday | Entry: 13:35, sell the ATM CE and ATM PE | Stop: each leg at entry premium × 1.5 | Exit: all at ~15:25 (heard "25"; transcript may be wrong) | Conditions: after the Phase 1 exit | Data: 1m option premiums | Testable: yes | Claim: combined with R11.1: MDD 13.41%, >100%/yr, WR 61% | Clarity: medium

**C. Forecasts to track:** None.

**D. Comment:** These are standard algo-style time-based strangle/straddle legs with per-leg SLs, and they are easy to replicate. The ">100% a year with 13% DD" claim is high for intraday selling and likely depends on the margin assumption and the pre-2025 weekly-expiry regime, so test 2024 vs 2025–26 separately. Exit times are garbled in the transcript.

---

## 1. Top 10 most promising rules

1. **R9.1 (V9) 9:30 ₹180 ITM premium breakout.** Fully mechanical, fixed SL/target/time exit, and only 1m option data is needed to backtest.
2. **R10.1 (V10) 9:30 gap-direction OTM sell (₹30–42, 1–1.5% OTM, SL 18, exit 15:15).** Exact rules, one trade a day, and the speaker claims published 12-month data to cross-check.
3. **R11.1 (V11) 9:16 OTM2 strangle with 50% per-leg SL.** A standard, fully specified algo structure; claimed MDD 13.41% can be verified.
4. **R11.2 (V11) 13:35 ATM straddle with 50% per-leg SL.** An afternoon theta-capture leg that is cheap to test alongside R11.1.
5. **R1.1 (V1) EURUSD Asia-range sweep + 5m BOS, 1:2.** Clear session-based logic with an entry window, re-entry cap and time exit; a known liquidity-sweep edge.
6. **R2.1 (V2) NY-open 2H range false breakout, 1:2.** Mechanical, handles DST, and can be tested across crypto/forex/index CFDs.
7. **R5.1 (V5) Iron condor 50% TP / 100% SL / 15-DTE exit.** A widely studied management framework; parameterise the strikes and test on Nifty monthlies.
8. **R4.1 (V4) PD-level sweep-and-reclaim in the opening session.** Defined levels and trigger; only an SL/target assumption needs adding.
9. **R4.2 (V4) Break-retest continuation with a 50%-pullback close trigger.** A concrete numeric trigger; it pairs with R4.1 as the opposite case.
10. **R7.1 (V7) Gap-day volume-exhaustion reversal.** A distinct volume-based signal on gap days that can be made numeric (shrinking body + volume for 2 bars).

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.1 Asia-range sweep + 5m BOS reversal",intraday,Forex EURUSD,"Session boxes; 15m context; 5m entry","After Asia close price sweeps Asia high (short) or low (long); enter on 5m candle that breaks structure the other way","Above sweep/entry candle high (below low for longs)","Target 1:2 R; time exit by 3-4 PM (timezone not given)","Entry between Asia close and London open; check nearby S/R; follow 4H bias","EURUSD 5m OHLC with session times",yes,"22 trades, 68.2% WR, +38.5% Jan-early Mar; ~10%/month; target in ~1.5h",medium
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.2 Fixed 2% risk sizing",other,Forex,Per trade,n/a,"Lots sized so SL = 2% of equity","Target = 4% (1:2)",none,"Equity, SL distance",yes,none,high
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.3 Re-entry rule",intraday,Forex EURUSD,5m,"Re-enter only after a valid entry's SL is hit following a valid sweep and a new BOS forms","Above new high","1:2 R","Max 2 entries per day","EURUSD 5m OHLC",yes,none,medium
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.4 Skip tight/sideways Asia range",intraday,Forex EURUSD,Asia session,"Skip setup when Asia session is very sideways",n/a,n/a,"Range threshold not given","Asia session range history",partly,"Avoids 3-4 losses per month",low
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.5 Breakeven or half-book at S/R",intraday,Forex EURUSD,5m,n/a,"Move SL to breakeven when S/R lies before target","Book 50% at that S/R","S/R definition not given","5m OHLC, S/R levels",partly,none,medium
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.6 Impulse entry at level tested 2-3 times",intraday,Forex EURUSD,5m,"If level tested 2-3 times enter on touch without waiting for candle close","Above high","1:2 R",none,"5m OHLC",partly,none,low
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.7 4H structure bias switch",swing,Forex EURUSD,4H,"If last 4H swing low breaks take shorts only (mirror for longs)",n/a,n/a,"Swing definition not given","4H OHLC",partly,none,medium
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.8 Bearish-engulfing trigger variant",intraday,Forex EURUSD,5m,"After sweep of Asia high short on bearish engulfing candle instead of BOS","Above engulfing high","1:2 R","Same session window","5m OHLC",yes,"More trades, slightly lower win rate",medium
Packet_2026-12-03_09,m_xfJNbi6_Y,"How To Backtest a Trading Strategy For Consistent Profits (My EXACT Strategy with Examples)","R1.9 Pair selection by 6-month daily consolidation",other,Forex,Daily,"Prefer pairs in a daily range for the last 6 months",n/a,n/a,"Range definition not given","Daily OHLC",partly,"More predictable",low
Packet_2026-12-03_09,n2eHieivtXw,"Master 5:30 Pm Trading Strategy in 10 Minutes | Trading for Beginners | Trading Strategies","R2.1 NY-open 2H range false breakout",intraday,"Crypto likely (instrument not named)","2H range; 5m entry","After 19:30 IST a 5m candle closes outside the 17:30-19:30 range and the next candle closes back inside; trade back toward range","Slightly beyond swing high/low of false break (buffer not given)","1:2 R","US winter use 18:30-20:30 IST; first signal only not given; last entry time not given","5m OHLC, DST calendar",yes,"One month: 10 wins, 2 losses, 12 no-trade days; 1.5x in a month at 4% risk (inconsistent)",high
Packet_2026-12-03_09,oSNjs5gDEqE,"(title not given)","R3.1 Nifty call ratio spread 1x2 for credit",options,Nifty,"Positional, 1-3 weeks to expiry","Buy 1 call (24100 @190), sell 2 higher calls with premium >= Rs100 (2 @108; strike ~24500 derived) for net credit","Adjust if loss > Rs500 (unclear; transcript may be wrong); no hard SL","Square off 100% at ~1.9-2% profit on margin","Prefer high VIX (level not given)","Nifty option chain history, VIX",partly,"Safe to 24926 (+8.7%); credit Rs2814 ~2-2.5% of Rs1L margin",medium
Packet_2026-12-03_09,oSNjs5gDEqE,"(title not given)","R3.2 Roll long call up after big gain",options,Nifty,Positional,"When long call roughly doubles (165 to 359) sell it and buy next strike up (24200 to 24300)",n/a,n/a,"Trigger multiple not given","Option prices",partly,none,low
Packet_2026-12-03_09,oSNjs5gDEqE,"(title not given)","R3.3 Seller profit booking at ~2% of margin",options,Nifty,Positional,n/a,n/a,"Close full position when open profit >= ~2% of margin; partial lots earlier",none,"Margin, P&L series",yes,none,medium
Packet_2026-12-03_09,oSNjs5gDEqE,"(title not given)","R3.4 Sell premium in high VIX and last 1-1.5 weeks",options,Nifty,Monthly expiry cycle,"Open short-premium structures when VIX elevated (threshold not given)",n/a,n/a,"Theta fastest in last 1-1.5 weeks","VIX, option chain",partly,"Higher premiums give more cushion",medium
Packet_2026-12-03_09,p-6BDQWo5tY,"I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying","R4.1 PD-level sweep-and-reclaim reversal",options,Nifty/Sensex,5m,"Price trades through PDH/PDL/PDC/near-close swing then a 5m candle closes back; buy option when that candle's high (low for shorts) breaks; safer: wait for opposite-colour candle high/low break","Number not given (logical: beyond sweep extreme)",Number not given,"9:15-12:00 only","Nifty 5m OHLC, previous-day H/L/C",partly,none,medium
Packet_2026-12-03_09,p-6BDQWo5tY,"I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying","R4.2 PD-level break-retest continuation",options,Nifty/Sensex,5m,"Level breaks then retest/correction/sideways; enter on break of post-breakout high OR candle close above 50% of pullback",Number not given,Number not given,"Skip direct break without retest; 9:15-12:00","5m OHLC, PD levels",partly,none,medium
Packet_2026-12-03_09,p-6BDQWo5tY,"I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying","R4.3 Opening-session time filter",intraday,Nifty/Sensex,5m,"Trade only 9:15 to 11:30-12:00",n/a,"No new entries after 12:00-12:30","Applies on expiry days too","Intraday timestamps",yes,"Opening gives decent opportunity daily",high
Packet_2026-12-03_09,p-6BDQWo5tY,"I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying","R4.4 Daily-trend size-up",intraday,Nifty/Sensex,"Daily + 5m","If daily shows breakout/large candles in trade direction increase quantity",n/a,n/a,"Multiplier not given","Daily OHLC",partly,none,low
Packet_2026-12-03_09,p-6BDQWo5tY,"I Finally Discovered Best Nifty Option Trading Strategy for 2027 | Bank nifty | Sensex Option Buying","R4.5 Clustered-level chop filter",intraday,Nifty/Sensex,5m,"If open is between close-together levels (e.g. PDH ~ PDC) and price oscillates reduce/skip trades",n/a,n/a,"Distance threshold not given","PD levels, open price",partly,none,low
Packet_2026-12-03_09,p6Ri6prlJHE,"Iron Condor Live Trade in Hindi | Market Gire To Kya Karein | Nifty Option Selling","R5.1 Nifty iron condor 50% TP / 100% SL / 15-DTE exit",options,Nifty monthly,Positional,"Sell OTM put and OTM call with long wings (e.g. 22750 PE / 23950 CE at Nifty 23200); entry ~15:00; entry DTE not given","Close if loss = 100% of credit","Close at 50% of credit OR at 15 DTE whichever first","Wing width and delta not given; asymmetric strikes -1.9%/+3.2%","Nifty option chain history",yes,"~3%/month on margin; ~25%/year",medium
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.1 Expiry-day-only option buying",options,Nifty/Sensex weekly,Intraday,"Buy options only on the weekly expiry day of the index traded (weekday not given); ~3 trades per expiry day","Fixed before entry (size not given); daily loss cap Rs20000","Level-based; min 1.5R","No trades on non-expiry days","Expiry calendar, intraday option prices",partly,"Expiry-day seller panic gives buyer an edge",medium
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.2 Minimum 1.5R target for option buys",options,Index options,Intraday,"Take trade only if target >= 1.5x SL","Fixed pre-entry; no averaging","At least 1.5R; can hold to 3-6R at levels",none,"Option prices, charges",yes,"Needed to offset charges over ~50 trades",high
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.3 Expiry-day cheap-premium spike",options,Nifty/Sensex,Expiry day,"Buy when a ~Rs30 sold premium starts expanding toward Rs50-60 expecting seller short covering",Number not given,Number not given,"Expiry day only; ATM premium ~200 at cycle start decays to ~30","Intraday option chain on expiry days",partly,"Expiry last-move spikes come from sellers exiting",low
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.4 One-sided buying on big gap days",options,Nifty/Sensex,Intraday,"After big gap decide buy-on-dip vs sell-on-rise and buy only calls OR only puts",Not given,Not given,"Gap size threshold not given","Gap size, intraday OHLC",no,"Most losses come on big gap days",low
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.5 Seller: indices only and hedge overnight",options,Nifty/Sensex,"Intraday/overnight","No stock options; naked shorts allowed intraday only",n/a,"Every overnight short fully hedged","Gap risk: stocks +/-10%; BankNifty -1500 pts (~5%) in 2019","Gap distribution data",partly,"Overnight naked loss example 45L vs 10L max gain",medium
Packet_2026-12-03_09,rlaE1SruPZw,"Profitable Option Buyer ki secret Strategy (No Fake P&L) | Bank nifty Intraday Option Buying","R6.6 Directional selling in next expiry with roll-down",options,Nifty,Multi-day,"For directional shorts sell the next weekly expiry not the current one",Not given,"Roll short strike 100 pts closer as move continues (25000 to 24900 to 24800)","Current expiry only for straddle/strangle","Option chain history",partly,"Avoids expiry-day gamma blast",medium
Packet_2026-12-03_09,tBekOb9gYyY,"Volume Price Analysis (VPA) Breakout Strategy | Find Strong Breakout Trades","R7.1 Gap-day volume-exhaustion reversal",intraday,Nifty futures,5m,"After a gap if 2+ candles in gap direction show shrinking body AND falling volume buy (sell for gap-up) on break of reversal candle high (low)",Number not given,Number not given,"Gap ~198 pts in example (threshold not given); example entry after 9:35","Nifty futures 5m OHLCV",partly,"Volume filter raises WR/PF/expectancy",medium
Packet_2026-12-03_09,tBekOb9gYyY,"Volume Price Analysis (VPA) Breakout Strategy | Find Strong Breakout Trades","R7.2 Breakout needs big body + big volume",intraday,"Nifty futures/stocks",5m,"Take breakout only if breakout candle has large body AND volume above volume MA",Number not given,Number not given,"MA period and size thresholds not given","5m OHLCV",partly,"Volume filter raises WR/PF/expectancy",medium
Packet_2026-12-03_09,u-jhbd-NJ-U,"ना खाऊंगा, ना खाने दूँगा ! INDIA, MODI को ही खा गया | CWSJ-3924 | Sumeet Jain","R8.1 Discount PLI-driven growth narratives",investing,"Indian equities (auto/EV/electronics)",Long term,"Do not pay up for PLI-beneficiary stories; check actual PLI receipts and domestic value add in filings",n/a,n/a,"EVs: 60%+ parts imported; 60-70% of cost in imported components; only 13% of EVs qualify","Company filings, PLI disbursal data",partly,"Auto PLI ~23-24% of sales target; 19% of budget disbursed",low
Packet_2026-12-03_09,u-jhbd-NJ-U,"ना खाऊंगा, ना खाने दूँगा ! INDIA, MODI को ही खा गया | CWSJ-3924 | Sumeet Jain","R8.2 Governance red flag on subsidy probes",investing,Indian equities,Long term,"Avoid/exit companies named in PLI irregularity or SEBI probes",n/a,"On probe news","Example per speaker: allegation against Rajesh Exports (Rs147 cr)","SEBI orders, news",partly,none,medium
Packet_2026-12-03_09,uvut8SRcFGY,"Simple 9:30 AM Nifty Option Buying Strategy for Beginners and Busy Professionals","R9.1 9:30 Rs180 ITM premium breakout",options,Nifty weekly options (current expiry),"1m-5m premium chart","At 9:25 select CE and PE with premium closest to Rs180; buy the first to break and sustain above Rs180 near 9:30","Rs160 (-20 pts)","Rs220 (+40 pts) target; time exit 9:45 at market if neither hit","Entry ~9:30 only; sustain not defined","1m option premium history near ATM",yes,"70-75% success; Nifty +10 pts gives premium +7-8 pts",high
Packet_2026-12-03_09,uvut8SRcFGY,"Simple 9:30 AM Nifty Option Buying Strategy for Beginners and Busy Professionals","R9.2 9:45 breakeven trail variant",options,Nifty weekly options,1m,"Same as R9.1","At 9:45 if neither SL nor target hit move SL to entry (Rs180)","Rs220 target or exit at 10:00 latest","For experienced traders","1m option premiums",yes,"Risk-free after 9:45",high
Packet_2026-12-03_09,viacnKkpylg,"Nifty Intraday Weekly Option Selling | Options Trading Strategy | Weekly Expiry Option Selling","R10.1 9:30 gap-direction OTM option sell",options,Nifty weekly options,Intraday,"At 9:30 if Nifty < prev-day 15:15 price sell CE; if > sell PE; premium Rs30-42; strike 1-1.5% OTM; current-week expiry else next week","18 pts above entry premium (avg 19 incl. slippage)","Square off at 15:15 if SL not hit; no target","One trade per day; MIS","Nifty spot 1m/15m, intraday option premiums",yes,"12 months from 1 Aug 2025 profitable every month; monthly ~1-5% (heard)",high
Packet_2026-12-03_09,wMCR20CWeUM,"Intraday Options Selling Gave 2X Returns in 1 Year — Real Backtest Data","R11.1 9:16 OTM2 short strangle with per-leg 50% SL",options,Nifty weekly (current expiry),Intraday,"9:16 sell CE and PE 2 strikes OTM from ATM","Each leg individually at entry premium x 1.5","All open legs at 13:30 (also heard 14:15)","Current-week expiry only; no combined SL","1m Nifty option premiums",yes,"MDD 13.41%; >100%/yr; 61% WR",medium
Packet_2026-12-03_09,wMCR20CWeUM,"Intraday Options Selling Gave 2X Returns in 1 Year — Real Backtest Data","R11.2 13:35 ATM short straddle with per-leg 50% SL",options,Nifty weekly (current expiry),Intraday,"13:35 sell ATM CE and ATM PE","Each leg at entry premium x 1.5","All at ~15:25 (heard 25; transcript may be wrong)","After Phase 1 exit","1m option premiums",yes,"Combined with R11.1: MDD 13.41%, >100%/yr, WR 61%",medium
```

ALL VIDEOS DONE: 11
