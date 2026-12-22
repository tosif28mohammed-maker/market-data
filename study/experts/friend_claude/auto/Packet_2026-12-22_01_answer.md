# Packet_2026-12-22_01 — Answer

Note: video upload dates are not in the packet. "Noted 2026-12-22" = date this packet was processed; check the actual video date before scoring any forecast.

---

### Video 1: Find Powerful Stock Breakouts with MACD + ADX | Trading Strategy | Trading Edge by PhonePe Invest | 9zK7iouV4l8
Useful: YES

A. Key points
1. One scanner meant to catch both long-duration base breakouts and short-duration breakouts inside a running rally (second-stage entry when a stock never gives a deep dip).
2. MACD = 12 EMA minus 26 EMA; signal = 9 EMA of MACD. MACD above zero = positive momentum zone, below zero = negative.
3. MACD crossing above signal from a low level (near/below zero) = long-term base breakout; crossing above signal again after a dip while MACD is already high (above zero, in a rally) = short-term breakout.
4. ADX filter: ADX must be at least 20; it may dip below 25 during the consolidation before the breakout but must stay above 20. +DI must be above -DI.
5. Trend filter: Close > 20 EMA and 20 EMA > 200 EMA (no bottom fishing).
6. Volume on breakout day well above normal adds confidence (multiple not given). Breakout = close above previous highs / horizontal line of the consolidation.
7. Examples (daily chart): KFin Tech (ADX 33, near all-time high, inverted head-and-shoulders-like), Shadowfax (narrow-range short base), Angel One (ADX 34, highest volume that day, short-term breakout after an earlier long-term one), Motilal Oswal, Minda (ADX 33, long-term breakout).
8. Sector confirmation: when two stocks of the same sector (Angel One + Motilal Oswal = capital markets) appear in the scan together, the sector up-move has higher probability.
9. Part of the consolidation-breakout criteria was cut from the transcript ("..."); stop-loss and exit were not given.

B. Rules
- R1: MACD+ADX trend breakout scan — Type: swing/positional — Market: Indian stocks — Timeframe: daily — Entry: buy on the day (or next open) when MACD(12,26) crosses above signal(9) AND close breaks above the consolidation/previous swing high — Stop: number not given — Exit: number not given — Conditions: ADX(14?) >= 20 (period not given), +DI > -DI, close > 20 EMA, 20 EMA > 200 EMA, breakout volume above average (multiple not given) — Data needed: daily OHLCV — Testable: partly (exit missing; test with fixed holding periods 5/10/20/40 days and ATR stops) — Claim: higher-probability breakouts when all conditions meet (no statistic) — Clarity: medium
- R2: Classify the MACD crossover — long-term base breakout if crossover happens with MACD at/below zero; short-term continuation breakout if crossover happens with MACD above zero after a dip — Type: swing — Market: Indian stocks — Timeframe: daily — Entry: as R1 — Stop: number not given — Exit: number not given — Conditions: R1 filters — Data needed: daily OHLCV — Testable: partly (compare forward returns of the two classes) — Claim: both types work — Clarity: medium
- R3: Sector cluster confirmation — prefer R1 signals when 2+ stocks of the same sector trigger on the same day — Type: swing — Market: Indian stocks by sector — Timeframe: daily — Entry: R1 — Stop/Exit: number not given — Conditions: >=2 same-sector signals same day — Data needed: daily OHLCV + sector map — Testable: partly — Claim: higher probability sector move — Clarity: medium

C. Forecasts to track
- None with a time frame (only stocks shown as current scan hits: KFin Tech, Shadowfax, Angel One, Motilal Oswal, Minda; noted 2026-12-22, video date unknown).

D. Comment
The ADX "20 floor, can sag below 25 in base" detail and the zero-line split of MACD crossovers are testable refinements. Weakness: no stop/exit, the consolidation definition was cut from the transcript, and examples are hand-picked winners.

---

### Video 2: Trend Following with Harold de Boer of Transtrend | Top Traders Unplugged 124 | Top Traders Unplugged | OCRXCiL1JHQ
Useful: PARTLY

A. Key points
1. Trend following / managed futures beat other strategies in 2022; the 2010s were a "CTA winter".
2. Crowding: when everyone buys at the same moment there is large market impact; big size is only possible if you do different things at different moments.
3. CTAs with ~zero return in 2021 that traded mainly interest-rate instruments (not commodities) did very well in 2022 — the instrument mix drives results.
4. Warning against optimising a program only on the last ~12-15 years (post-2008 era with low/falling rates); hypothetical back-tests are easy to make look good.
5. Execution: decide in advance the conditions at which you are willing to buy/sell (resting orders) so you act as a liquidity provider instead of paying the liquidity premium.
6. Diversification across many low-correlated markets is the source of their returns; market access risk exists (1998 Malaysia capital controls stopped palm-oil trading).
7. Returns come from carrying risk that society wants to transfer via futures.

B. Rules
- R1: Back-test across regimes, not only the post-2008 low-rate era — any rule must be checked on sub-periods with rising rates (e.g., 2022) — Type: other (research) — Market: all — Timeframe: any — Entry/Stop/Exit: number not given — Conditions: split history by rate regime — Data needed: long history + rates — Testable: partly — Claim: optimising on 12-15 recent years misleads — Clarity: medium
- R2: Liquidity-provider execution — place pre-planned limit orders at trigger levels instead of market orders at signal time — Type: other (execution) — Market: futures/stocks — Timeframe: any — Entry: limit at pre-set level — Stop/Exit: number not given — Conditions: none given — Data needed: intraday price — Testable: partly (compare fill price vs signal close) — Claim: avoids paying liquidity premium — Clarity: low

C. Forecasts to track
- None.

D. Comment
No trading parameters; value is research hygiene (regime-split back-tests, crowding). Useful mainly as a check on our own back-tests.

---

### Video 3: 052: An 'unfair trading advantage' with Tomas Nesnidal [AUDIO ONLY] | Better System Trader | TTBdxGXHmrs
Useful: YES

A. Key points
1. "Market internals" = exchange-wide data feeds based on price, volume or volatility: TICK, UVOL (up volume), DVOL (down volume), VIX, and ratios of these.
2. "Super filter": add internals to an existing strategy; do not go long when exchange-wide volume pressure is strongly to the downside (DVOL dominating UVOL).
3. Internals can also drive exits: if holding a long and overall market pressure turns to selling, exit, tighten the stop, or move the stop to break-even.
4. Simple ways to use internals: ratios (UVOL/DVOL), Bollinger Bands on internals, moving-average crossovers on internals.
5. Claimed results on his own systems: drawdown cut by 50% or slightly more; net-profit/drawdown ratio improved by up to 100%; failed strategies turned profitable; profit factor increased.
6. Applied to a very simple breakout strategy (a few lines of code) in his case studies.
7. India equivalent (our mapping, not his): NSE advance/decline, up-volume vs down-volume of Nifty 500 stocks, India VIX.

B. Rules
- R1: Breadth/volume super-filter on longs — skip long entries of any base strategy when market down-volume clearly exceeds up-volume — Type: intraday/swing filter — Market: index/stocks (India: Nifty 500 breadth) — Timeframe: intraday or daily — Entry: base strategy long only if UVOL/DVOL > threshold (threshold not given) — Stop: base strategy — Exit: base strategy — Conditions: internals computed on whole exchange — Data needed: per-stock up/down volume (from daily/intraday stock data), A/D — Testable: partly (threshold and base strategy to choose) — Claim: drawdown -50% or more, NP/DD up to +100% — Clarity: medium
- R2: Internals-based exit — while long, if internals turn to selling pressure, exit or move stop to break-even/tighten — Type: intraday/swing — Market: index/stocks — Timeframe: intraday/daily — Entry: base strategy — Stop: break-even or tighter on internals flip — Exit: on internals flip — Conditions: number not given — Data needed: as R1 — Testable: partly — Claim: protects open longs — Clarity: medium
- R3: Indicators on internals — use MA crossover or Bollinger Band breaks of the UVOL/DVOL ratio (or A/D line) as regime switch — Type: other (filter) — Market: index — Timeframe: intraday/daily — Entry/Stop/Exit: number not given (MA/BB lengths not given) — Conditions: none — Data needed: breadth series — Testable: partly — Claim: no statistic — Clarity: low

C. Forecasts to track
- None.

D. Comment
New for us: a breadth "veto" layer on top of existing rules — we can build Nifty 500 up/down volume from our own daily data and test it on our breakout rules. Weakness: all numbers are the speaker's own claims with no thresholds disclosed.

---

### Video 4: Money Market Operations as on December 20, 2026 | RBI press releases (article) | rbi-prid-64229
Useful: NO — official liquidity data release (MSF 6.25%, SDF 5.75% as per notes); no rule; could only serve as a daily system-liquidity series for a future macro test.

---

### Video 5: The Most Expensive Word in Your Portfolio Is "Meanwhile" | freefincal (article) | freefincal-meanwhile
Useful: NO — generic advice about not postponing decisions; no numbers or rules.

---

### Video 6: Auction of Government of India Dated Securities | RBI press releases (article) | rbi-prid-64231
Useful: NO — G-sec auction procedure (bid windows 10:30-11:00 non-competitive, 10:30-11:30 competitive, ACU 09:00-09:30); no equity rule.

---

### Video 7: ECB updates macroprudential policy strategy ... releasable capital buffers | ECB press (article) | ecb-pr261221_1
Useful: NO — European bank regulation; the Gemini "rule" ("monitor exposure") has no entry/exit and is not tradable for us.

---

### Video 8: Money Market Operations as on December 19, 2026 | RBI press releases (article) | rbi-prid-64228
Useful: NO — daily liquidity data release; no rule.

---

### Video 9: RBI to conduct 28-day Variable Rate Repo (VRR) auction under LAF on December 22, 2026 | RBI press releases (article) | rbi-prid-64232
Useful: NO — liquidity event notice (Rs 1,25,000 crore, window 09:30-10:00 AM on 22 Dec 2026, reversal 19 Jan 2027); no rule.

---

### Video 10: RBI issues ... (Secondary Market Transactions in Government Securities) Directions, 2026 | RBI press releases (article) | rbi-prid-64230
Useful: NO — regulatory directions for G-sec/repo market; no rule.

---

### Video 11: 34th Meeting of the FSDC Sub-Committee | RBI press releases (article) | rbi-prid-64233
Useful: NO — administrative meeting note; no rule.

---

### Video 12: Mastering Short-Term Trading | ft. Roy Niederhoffer | Top Traders Unplugged 142 | Top Traders Unplugged | dAfU84Bw3jk
Useful: PARTLY

A. Key points
1. Short-term (contrarian/volatility) strategies show negative or low correlation to equities and bonds and tend to do best when realised volatility spikes — useful as a hedge sleeve.
2. Build models around persistent behavioural biases/emotional reactions, not machine-learning feature discovery on raw tick data.
3. ML "step 1" (raw feature discovery) is fragile to exogenous shocks (e.g., surprise Fed-chair news); later validation steps (2-10) are useful.
4. Judge liquidity by execution cost relative to volatility and position size, not by visible order-book depth.
5. Gemini's rule is vague (no trigger size, no exit); rewritten below. Numbers not given anywhere.

B. Rules
- R1: Short-term contrarian after an emotional move — after an unusually large 1-day move in an index (size not given; e.g., beyond k standard deviations, k to be varied), take the opposite position — Type: swing — Market: Nifty/Bank Nifty/sector indices — Timeframe: daily — Entry: next open after the extreme day — Stop: number not given (vol-based) — Exit: on reversion or after N days (N not given) — Conditions: works best when realised volatility is rising — Data needed: daily index OHLC, realised vol, India VIX — Testable: partly — Claim: performs well in vol spikes, offsets long-only drawdowns — Clarity: low
- R2: Liquidity screen by cost/volatility — rank instruments by (spread + impact) / daily volatility for chosen size — Type: other — Market: stocks/options — Timeframe: any — Entry/Stop/Exit: not applicable — Conditions: none — Data needed: bid-ask, volume, volatility — Testable: no (needs quote data) — Claim: better than order-book depth — Clarity: medium

C. Forecasts to track
- None.

D. Comment
Key idea worth testing: contrarian short-term returns conditional on rising realised vol / India VIX. Weakness: no parameters; Gemini notes only.

---

### Video 13: Why Is the Market Volatile Despite Strong Signals? Nifty & Bank Nifty Levels | Anil Singhvi | Zee Business | iXpvujVjSE0
Useful: YES

A. Key points
1. On that expiry day, 26,000 had the highest call OI on both the weekly and the monthly series — technical reason the market could not hold above 26,000.
2. Observed pattern: on days with weak opening cues (Dow fell, FII selling figure, crude up) the market gaps down and recovers immediately; the opposite case (strong cues) was cut from the transcript (implied: gap-ups fade).
3. Cues that day were positive: trade-deal news, rupee strengthened to 92, crude below 85, Dow futures +450 then +350 points — yet the market stayed range-bound.
4. Nifty levels (rest of day): strong support 25,700-25,825 (buy); profit booking 26,050-26,150; that day's high 26,050, previous day's high 26,046; sell had been advised in 26,040-26,140 and the market turned exactly there.
5. Nifty close above 26,150 → treat as breakout and look for a breakout trade next day.
6. Bank Nifty: intraday strong support 63,700-64,000 (buy); profit booking 64,575-64,775; if it goes to 63,900 it can go to 63,700 ("63,9ूतक" — transcript may be wrong).
7. Close above 26,000 (Nifty) and 64,700 (Bank Nifty) that day = positive.

B. Rules
- R1: Gap-down on weak overnight cues gets bought — buy Nifty at open when it gaps down on negative global/FII/crude cues — Type: intraday — Market: Nifty, Bank Nifty — Timeframe: daily (open→close) — Entry: buy at open (or after first 5-15 min) on gap-down — Stop: number not given — Exit: close same day — Conditions: gap size not given (vary 0.3%-1%); weak cue = Dow down / FII net sell / crude up previous day — Data needed: daily OHLC Nifty, Dow, FII flows, crude — Testable: yes — Claim: gap-downs recover immediately in the current phase — Clarity: medium
- R2: Gap-up on strong cues fades (implied, cut in transcript) — short/avoid longs at open after a large gap-up — Type: intraday — Market: Nifty — Timeframe: daily — Entry: open — Stop: number not given — Exit: close — Conditions: gap size not given — Data needed: daily OHLC — Testable: yes — Claim: market not holding gains despite positive cues — Clarity: low
- R3: Highest call OI strike shared by weekly and monthly series caps expiry-day close — Type: options/intraday — Market: Nifty — Timeframe: expiry day — Entry: sell rallies near the max-call-OI strike (26,000 example; sell zone 26,040-26,140) — Stop: close above zone top (26,150) — Exit: same day close — Conditions: same strike is max call OI in both weekly and monthly expiring — Data needed: option chain OI by strike, expiry dates, intraday prices — Testable: yes — Claim: market struggles to close above that strike — Clarity: medium
- R4: Close above upper range level → next-day breakout long (26,150 example) — Type: swing — Market: Nifty — Timeframe: daily — Entry: next day after close above range high — Stop: number not given — Exit: number not given — Conditions: range defined by repeated highs (26,046/26,050) — Data needed: daily OHLC — Testable: partly — Claim: none — Clarity: medium

C. Forecasts to track (noted 2026-12-22; video date unknown)
- Nifty: support 25,700-25,825, resistance 26,050-26,150 for rest of that session; close above 26,150 = breakout.
- Bank Nifty: support 63,700-64,000, resistance 64,575-64,775; close above 64,700 positive.

D. Comment
The "gap-down bought / gap-up faded" regime observation is directly testable on daily Nifty data and is a nice regime-dependent rule. Weakness: levels are discretionary; gap sizes and the strong-cue half were not stated.

---

### Video 14: How to avoid false breakouts in stock trading using Volume and Price Action! | Trading with Groww | ivHLaKG38qw
Useful: YES

A. Key points
1. Green/red volume bars do not mean more buyers/sellers — every trade has equal buy and sell quantity.
2. Put a moving average on volume (length not given); spikes far above the volume MA mean news/institutional activity (TCS example 11-13 July; from 15 Nov volume stayed above average all November while price rose).
3. Price up + volume up (above MA) = strong uptrend. Price down + volume up = strong downtrend (example: ~420 to 380, "almost 10% fall within 10 days" — 420→380 is ~9.5%).
4. Price moving with volume flat near its MA = weak trend that may reverse (Infosys example: ~10% down then ~10% back up within ~15 days, "dead-cat bounce", volume flat).
5. Market cycle: accumulation (flat volume) → mark-up (rising volume) → distribution (flat volume) → mark-down (rising volume).
6. Fake breakdown (Kotak Mahindra Bank, 15-min): support touched 3 times with high volume at each touch; the breakdown candle came on lower volume → market fell only 3-4 days, consolidated and went up.
7. Real breakout: volume steadily increasing into and on the breakout (same stock, channel and triangle examples); triangle breakout went 1730 → 1760 in 3 days, called "almost 3%" (1730→1760 is ~1.7% — transcript or speaker may be wrong).
8. Applies to support/resistance, channel, triangle, double top/bottom breakouts.

B. Rules
- R1: Volume-confirmed breakout — trade a breakout of support/resistance/channel/triangle only if breakout-bar volume > volume MA and higher than volume at previous touches of the level — Type: intraday/swing — Market: Indian stocks — Timeframe: 15-min and daily — Entry: close beyond level with volume confirmation — Stop: number not given — Exit: number not given — Conditions: level touched >= 3 times; volume MA length not given — Data needed: OHLCV intraday/daily — Testable: partly (exit missing; use fixed horizon/ATR) — Claim: breakouts with rising volume give strong moves — Clarity: medium
- R2: Low-volume breakdown = fake → reversal long — when a support touched 3+ times breaks on volume below the volume at prior touches/below MA, expect reversal up within 3-4 sessions — Type: swing — Market: stocks — Timeframe: 15-min/daily — Entry: buy on reclaim of the broken support (trigger not given) — Stop: below breakdown low (not stated, our proposal) — Exit: number not given — Conditions: as stated — Data needed: OHLCV — Testable: partly — Claim: market did not fall much and turned up — Clarity: medium
- R3: Price-volume trend classification — N-day trend with volume above its MA = continuation; trend with volume near MA = weak, expect reversal — Type: swing — Market: stocks/index — Timeframe: daily — Entry: continuation long when price up and volume > MA; fade/avoid when price up and volume <= MA — Stop/Exit: number not given — Conditions: N and MA length not given — Data needed: daily OHLCV — Testable: yes (with chosen N, e.g., 10/20 days) — Claim: flat-volume moves reverse (10% down, 10% up in 15 days example) — Clarity: medium

C. Forecasts to track
- None.

D. Comment
Mostly classic volume-price theory, but the "breakdown volume lower than volume at prior touches" comparison is a concrete, codable fake-break filter. Weakness: no MA length, no exits; the 3% claim for 1730→1760 is arithmetically wrong (~1.7%).

---

## Top 10 most promising rules (Packet_2026-12-22_01)
1. V13-R1 Gap-down on weak cues gets bought — simple, daily data only, regime-dependent; easy to test with gap-size sweeps.
2. V14-R1 Volume-confirmed breakout — concrete comparison of breakout volume vs prior-touch volume; fits our breakout studies.
3. V1-R1 MACD+ADX+EMA breakout scan — all filters numeric (ADX>=20, +DI>-DI, close>20EMA>200EMA); just add exits.
4. V3-R1 Breadth/volume super-filter — can be added to every existing long rule; claim of 50% lower drawdown worth checking.
5. V13-R3 Shared max-call-OI strike caps expiry close — testable with option-chain OI history.
6. V14-R2 Low-volume breakdown reversal — clear fake-break condition.
7. V14-R3 Price-volume trend classification — simple daily test across all stocks/sectors.
8. V12-R1 Contrarian after extreme day in rising-vol regime — tests a known behavioural edge with VIX conditioning.
9. V1-R2 MACD zero-line split (base vs continuation breakout) — tells which breakout type pays better.
10. V3-R2 Internals-based exit/tighten stop — exit improvement layer for existing rules.

## CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-22_01,9zK7iouV4l8,"Find Powerful Stock Breakouts with MACD + ADX","MACD+ADX trend breakout scan",swing,"Indian stocks",daily,"Buy when MACD(12,26) crosses above signal(9) and close breaks above consolidation/previous swing high","number not given","number not given","ADX>=20 (may sag below 25 in base but stays above 20); +DI>-DI; close>20 EMA; 20 EMA>200 EMA; breakout volume above average (multiple not given)","daily OHLCV",partly,"higher-probability breakouts when all conditions meet",medium
Packet_2026-12-22_01,9zK7iouV4l8,"Find Powerful Stock Breakouts with MACD + ADX","MACD crossover class: at/below zero = long-term base breakout; above zero after dip = short-term continuation breakout",swing,"Indian stocks",daily,"as MACD+ADX scan","number not given","number not given","same filters as scan; split by MACD level at crossover","daily OHLCV",partly,"both breakout types tradable",medium
Packet_2026-12-22_01,9zK7iouV4l8,"Find Powerful Stock Breakouts with MACD + ADX","Sector cluster confirmation: prefer signals when 2+ same-sector stocks trigger same day",swing,"Indian stocks by sector",daily,"MACD+ADX scan signal","number not given","number not given",">=2 same-sector signals on same day (e.g. Angel One + Motilal Oswal)","daily OHLCV, sector map",partly,"higher probability sector up-move",medium
Packet_2026-12-22_01,OCRXCiL1JHQ,"Trend Following with Harold de Boer of Transtrend","Back-test across rate regimes, not only post-2008 era",other,all,any,"number not given","number not given","number not given","split history into rising/falling rate regimes (e.g. 2022)","long price history, interest rates",partly,"optimising on last 12-15 years misleads",medium
Packet_2026-12-22_01,OCRXCiL1JHQ,"Trend Following with Harold de Boer of Transtrend","Liquidity-provider execution: pre-set limit orders at trigger levels instead of market orders",other,"futures/stocks",any,"limit order at pre-planned level","number not given","number not given","none given","intraday prices",partly,"avoids paying liquidity premium",low
Packet_2026-12-22_01,TTBdxGXHmrs,"An unfair trading advantage with Tomas Nesnidal","Breadth/volume super-filter: no longs when exchange down-volume dominates up-volume",intraday,"index/stocks (India: Nifty 500 breadth)","intraday or daily","base strategy long only if UVOL/DVOL above threshold (threshold not given)","base strategy","base strategy","internals computed on whole exchange","per-stock up/down volume, advance/decline",partly,"drawdown cut 50% or more; net profit/drawdown improved up to 100%",medium
Packet_2026-12-22_01,TTBdxGXHmrs,"An unfair trading advantage with Tomas Nesnidal","Internals-based exit: exit or move stop to break-even when internals flip to selling",swing,"index/stocks","intraday/daily","base strategy","break-even or tighter on internals flip","exit on internals flip","threshold not given","breadth / up-down volume series",partly,"protects open longs",medium
Packet_2026-12-22_01,TTBdxGXHmrs,"An unfair trading advantage with Tomas Nesnidal","MA crossover or Bollinger Band on UVOL/DVOL ratio as regime switch",other,index,"intraday/daily","number not given","number not given","number not given","MA/BB lengths not given","breadth series",partly,"no statistic",low
Packet_2026-12-22_01,dAfU84Bw3jk,"Mastering Short-Term Trading ft. Roy Niederhoffer","Short-term contrarian after extreme 1-day index move in rising-volatility regime",swing,"Nifty/Bank Nifty/sector indices",daily,"next open, opposite direction to extreme day (size not given)","number not given (vol-based)","on reversion or after N days (N not given)","realised volatility rising","daily index OHLC, realised vol, India VIX",partly,"performs well in vol spikes, offsets long-only drawdowns",low
Packet_2026-12-22_01,dAfU84Bw3jk,"Mastering Short-Term Trading ft. Roy Niederhoffer","Liquidity screen by execution cost relative to volatility and size",other,"stocks/options",any,"not applicable","not applicable","not applicable","none","bid-ask, volume, volatility",no,"better than order-book depth",medium
Packet_2026-12-22_01,iXpvujVjSE0,"Why Is the Market Volatile Despite Strong Signals? Anil Singhvi","Gap-down on weak overnight cues gets bought",intraday,"Nifty, Bank Nifty","daily open-to-close","buy at open (or after first 5-15 min) on gap-down","number not given","close same day","weak cue = Dow down / FII net sell / crude up; gap size not given","daily OHLC Nifty, Dow, FII flows, crude",yes,"gap-downs recover immediately in current phase",medium
Packet_2026-12-22_01,iXpvujVjSE0,"Why Is the Market Volatile Despite Strong Signals? Anil Singhvi","Gap-up on strong cues fades (implied, part cut in transcript)",intraday,Nifty,"daily open-to-close","short/avoid longs at open after large gap-up","number not given","close same day","gap size not given","daily OHLC",yes,"market not holding gains despite positive cues",low
Packet_2026-12-22_01,iXpvujVjSE0,"Why Is the Market Volatile Despite Strong Signals? Anil Singhvi","Strike with highest call OI in both weekly and monthly series caps expiry-day close",options,Nifty,"expiry day intraday","sell rallies near max-call-OI strike (26,000; sell zone 26,040-26,140)","close above 26,150","same-day close","same strike is max call OI in weekly and monthly expiring together","option chain OI by strike, expiry calendar, intraday prices",yes,"market struggles to close above that strike",medium
Packet_2026-12-22_01,iXpvujVjSE0,"Why Is the Market Volatile Despite Strong Signals? Anil Singhvi","Close above range top (26,150) = next-day breakout long",swing,Nifty,daily,"next day after close above range high","number not given","number not given","range from repeated highs (26,046 / 26,050)","daily OHLC",partly,"none",medium
Packet_2026-12-22_01,ivHLaKG38qw,"How to avoid false breakouts using Volume and Price Action","Volume-confirmed breakout: breakout volume above volume MA and above volume at prior touches",intraday,"Indian stocks","15-min and daily","close beyond level with volume confirmation","number not given","number not given","level touched 3+ times; volume MA length not given","intraday/daily OHLCV",partly,"breakouts with rising volume give strong moves (1730 to 1760 in 3 days)",medium
Packet_2026-12-22_01,ivHLaKG38qw,"How to avoid false breakouts using Volume and Price Action","Low-volume breakdown of 3-touch support = fake; expect reversal up within 3-4 sessions",swing,stocks,"15-min/daily","buy on reclaim of broken support (trigger not given)","below breakdown low (our proposal; not stated)","number not given","breakdown volume lower than volume at prior touches / below MA","OHLCV",partly,"market fell only 3-4 days then turned up",medium
Packet_2026-12-22_01,ivHLaKG38qw,"How to avoid false breakouts using Volume and Price Action","Price-volume trend classification: trend with volume above MA continues; trend with flat volume reverses",swing,"stocks/index",daily,"continuation long when price up and volume > MA; avoid/fade when volume <= MA","number not given","number not given","N and MA length not given","daily OHLCV",yes,"flat-volume moves reverse (10% down then 10% up in ~15 days example)",medium
```

ALL VIDEOS DONE: 14
