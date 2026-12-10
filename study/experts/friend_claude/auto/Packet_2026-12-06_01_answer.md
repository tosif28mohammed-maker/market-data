# Packet_2026-12-06_01 — Analysis of 26 videos

Notes on conventions
- "number not given" = the speaker/notes gave no number; nothing was guessed.
- "(transcript may be wrong)" = auto-caption number that looks garbled; written as heard plus the most likely reading.
- Rule IDs (R1.1, R1.2 …) match the rows in the CSV at the end.
- Several Gemini notes and transcripts have no recording date. Index levels (Nifty, Bank Nifty, gold) are tied to that day, so recheck the date before testing a level-based rule.

---

### Video 1: RBI Policy Good or Bad for Markets? Why Banks Gain From Rate Hike | Anil Singhvi | Zee Business | -x2k3v8lvPw
Useful: PARTLY

A. Key points
1. RBI hiked 50 bps when the consensus was 25 bps (hawkish surprise). The stated reason was CPI expected to stay above the 6% upper tolerance band for the next 2–3 quarters.
2. On the surprise, Nifty fell to 25,457 and Bank Nifty to 62,600. Both were pre-announced supports, and both indices made a V-shaped recovery from them.
3. Brent/crude falling back into the $91–92/bbl zone cushioned the market.
4. Bank margin thesis: floating-rate loans reprice within 2–6 days of a hike. Old deposits don't reprice, and new deposit rates take 3–6 months to rise. NIMs and profits therefore expand for 1–2 quarters (3–6 months).
5. Rate-hike losers: NBFCs, whose funding cost rises immediately; Auto and Real Estate, where about 90% of buyers use loans.
6. Implied sector rotation in a hike cycle: Banks outperform; NBFCs, Auto and Realty underperform.

B. Rules
- R1.1 Rule: After an RBI repo hike, go long Bank Nifty or large banks and hold for 1–2 quarters (NIM expansion window). Type: positional. Market: India – Bank Nifty / bank stocks. Timeframe: 3–6 months. Entry: close on the policy day or the next open after a hike. Stop: thesis-based (asset quality / credit cost deterioration); no price stop given (number not given). Exit: after 1–2 quarters, or when deposit repricing catches up (NIM peaks). Conditions: hike announced; for the strongest version, hike > consensus. Data needed: RBI policy dates and sizes since 2000, Bank Nifty and Nifty daily closes, bank NIMs by quarter. Testable: yes. Claim: banks' NIMs/profits are "bumper" for 1–2 quarters after a hike. Clarity: medium.
- R1.2 Rule: In a hike cycle, pair trade long Bank Nifty vs short (or underweight) Nifty Financial Services ex-banks / NBFC basket, Nifty Auto and Nifty Realty. Type: positional. Market: India sector indices. Timeframe: cycle length (months). Entry: at the first hike of the cycle (sell-on-rise in NBFC/Auto/Realty). Stop: sector breaks above previous major swing high (level number not given). Exit: when RBI pauses or signals cuts. Conditions: hike cycle active. Data needed: RBI rate history, sector indices daily. Testable: yes. Claim: banks outperform, rate-sensitives underperform. Clarity: medium.
- R1.3 Rule: Pre-defined supports hold on event shocks: buy the first test of a pre-announced support on a policy-surprise day if it holds (V-shape). Type: intraday. Market: Nifty 25,457 / Bank Nifty 62,600 (that day's levels). Timeframe: intraday. Entry: bounce from the support on event day. Stop: number not given. Exit: number not given. Conditions: event-driven gap/fall into the level. Data needed: intraday data plus the analyst's published levels. Testable: partly (needs an archive of his published levels). Claim: levels were "exact". Clarity: low.

C. Forecasts to track
- CPI to stay above 6% for the next 2–3 quarters (date of video not given, so check against the policy date).
- Bank NIMs to expand over the next 1–2 quarters after the hike.

D. Comment
The asymmetric pass-through idea is useful, but in India only EBLR (repo-linked) loans reprice fast, and usually at a reset date rather than in "2–6 days". MCLR loans lag 6–12 months. So the effect varies by bank: it is strong for banks with high EBLR share and a CASA-heavy book, and weak for deposit-hungry banks. The video date isn't given, so verify that a 50 bp hike actually happened before using its levels.

---

### Video 2: Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi | Zee Business | 1BHM1tAdajY
Useful: PARTLY

A. Key points
1. Triggers: FII cash selling of ₹29,000–30,000 cr in 4 days (₹44,000 cr net in September), crude up $4 to about $100/bbl, Dow futures down about 350 points, rupee weak, India VIX up from above 14 to 15.5–16.
2. Nifty: final key support 22,175–22,325. A daily close below 22,550 means more downside.
3. Bank Nifty: daily support 53,850–54,100. A daily close below 54,150 points to the 52,800–53,250 major support.
4. In panic sell-offs, only three buyer groups stay active: MFs deploying SIP flows, selective long-term investors, and short-sellers covering.

B. Rules
- R2.1 Rule: If India VIX rises above 14 and spikes to 15.5–16, avoid aggressive longs or add a hedge. Unwind when VIX returns below 14. Type: options/other (risk filter). Market: India – Nifty. Timeframe: daily. Entry: VIX close > 14 (stress zone 15.5–16). Stop: number not given. Exit: VIX close < 14. Conditions: none. Data needed: India VIX daily, Nifty daily. Testable: yes. Claim: VIX > 14 = stress and downside pressure. Clarity: medium.
- R2.2 Rule: Nifty daily close < 22,550 → short, targeting 22,175–22,325. Type: swing. Market: Nifty spot/futures. Timeframe: daily. Entry: daily close below 22,550. Stop: number not given (logical choice: close back above 22,550, untested). Exit: 22,175–22,325. Conditions: FII selling plus crude rising (context). Data needed: Nifty daily. Testable: partly (one-off level). Claim: none. Clarity: high for the level, low for the stop.
- R2.3 Rule: Bank Nifty daily close < 54,150 → short, targeting 52,800–53,250. Type: swing. Market: Bank Nifty. Timeframe: daily. Entry: daily close below 54,150. Stop: number not given. Exit: 52,800–53,250. Conditions: none. Data needed: Bank Nifty daily. Testable: partly. Claim: none. Clarity: medium.
- R2.4 Rule: A crude jump of about $4 in a short span toward $100/bbl (e.g. $96 → $100) is a short-term bearish signal for Indian equities, so hedge or short the index. Type: macro. Market: Brent/WTI → Nifty. Timeframe: days. Entry: crude +$4 within a few days and approaching $100. Stop: number not given. Exit: crude pulls back or stabilises (number not given). Conditions: none. Data needed: Brent daily, Nifty daily. Testable: yes (event study: crude +$4 in ≤5 days → Nifty next 5/10/20-day returns). Claim: none. Clarity: medium.
- R2.5 Rule: Heavy FII cash selling (≈₹29–30k cr in 4 sessions) is a crash trigger. Type: macro. Market: India. Timeframe: days–weeks. Entry: cumulative 4-day FII cash net sell ≥ ₹29,000 cr → defensive stance. Stop/Exit: number not given. Data needed: NSE/NSDL FII daily cash data. Testable: yes. Claim: none. Clarity: medium.
- R2.6 Rule: In panic sell-offs, short covering is a major source of bounce liquidity. Type: other. Testable: no (no measurable trigger). Clarity: low.

C. Forecasts to track
- Nifty toward 22,175–22,325 if it closes below 22,550; Bank Nifty toward 52,800–53,250 if it closes below 54,150 (video date not given).

D. Comment
The VIX "> 14 = stress" threshold is weak: India VIX has spent most of its history above 14, so as stated the rule is on most of the time. A relative trigger (e.g. a VIX rise of 15%+ in 1–3 days) is more testable. Calling VIX levels "%" is a minor mislabel. The level rules have no stop, so define one before testing.

---

### Video 3: Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi | Zee Business | 7QEzTZLbeNE
Useful: YES

A. Key points
1. Crude above $95/bbl puts downside pressure on Indian equities.
2. US 10-year yield above 5% and DXY near 105 are macro headwinds. (A US10Y above 5% would be a multi-decade high; it may be the 30Y yield, so verify.)
3. Heavy call OI at 26,000 (weekly and monthly expiry) is the Nifty resistance hurdle.
4. Nifty: support 25,350–25,525; resistance/profit-booking 25,725–25,825. A daily close < 25,700 means short-term weakness.
5. Bank Nifty: support 62,950–63,250; resistance 63,700–64,000. A daily close < 63,700 means weakness.
6. Nifty Midcap Select breakout is confirmed by 3 consecutive daily closes > 14,350. Dips that hold above 13,900–14,000 are routine corrections.
7. Nifty Smallcap 100 breakout is confirmed by 3 daily closes > 19,400. Pullbacks above 19,000 are routine.
8. After a big rally (e.g. Nifty +4,000 pts), don't deploy fresh money while crude > $95. Deploy when crude turns down.

B. Rules
- R3.1 Rule: 3-close breakout confirmation on Nifty Midcap Select: after 3 consecutive daily closes > 14,350, buy dips and hold while the index closes above the 13,900–14,000 zone. Type: swing/positional. Market: Nifty Midcap Select (index/ETF/futures). Timeframe: daily. Entry: after the 3rd consecutive close > 14,350, on a pullback (pullback size not given). Stop: daily close < 13,900. Exit: daily close < 13,900–14,000 (no target given). Conditions: none. Data needed: index daily closes. Testable: yes (generalise: N=3 closes above a prior resistance, stop at prior base). Claim: dips above 13,900–14,000 are "routine". Clarity: high.
- R3.2 Rule: The same logic on Nifty Smallcap 100: 3 daily closes > 19,400 = breakout; hold while closes stay > 19,000. Type: swing/positional. Market: Nifty Smallcap 100. Timeframe: daily. Entry: after 3 closes > 19,400 (buy/hold). Stop: daily close < 19,000. Exit: daily close < 19,000. Data needed: index daily. Testable: yes. Clarity: high.
- R3.3 Rule: Crude filter for fresh investing: after a large rally, pause fresh equity deployment while Brent > $95, and resume when crude turns down. Type: investing/macro. Market: Nifty. Timeframe: weeks–months. Entry: crude was > $95 and is now falling (definition of "turning down" not given; e.g. close below its 10-DMA, untested). Stop/Exit: number not given. Conditions: preceding large rally (example: Nifty +4,000 pts). Data needed: Brent daily, Nifty daily. Testable: yes. Claim: crude > $95 is negatively correlated with Indian equities. Clarity: medium.
- R3.4 Rule: The strike with maximum call OI (26,000) is expiry-period resistance; avoid fresh longs and book profit near it. Type: options/intraday. Market: Nifty. Timeframe: expiry week. Entry: no long near the max-call-OI strike; book profit there. Stop/Exit: number not given. Conditions: weekly/monthly expiry; max call OI at that strike. Data needed: NSE option-chain OI history by expiry. Testable: yes (does Nifty close below the max-call-OI strike at expiry more often than chance?). Claim: strong hurdle. Clarity: medium.
- R3.5 Rule: Nifty daily close < 25,700 → short-term weakness toward 25,350–25,525; resistance 25,725–25,825. Type: swing. Market: Nifty. Entry: close < 25,700. Stop: number not given. Exit: 25,350–25,525. Testable: partly. Clarity: medium.
- R3.6 Rule: Bank Nifty daily close < 63,700 → weakness toward 62,950–63,250; resistance 63,700–64,000. Type: swing. Market: Bank Nifty. Entry: close < 63,700. Stop: number not given. Exit: 62,950–63,250. Testable: partly. Clarity: medium.
- R3.7 Rule: Macro headwind filter: US10Y > 5% and DXY ≈ 105 → reduce Indian equity risk. Type: macro. Timeframe: weeks. Entry/Exit: thresholds only (actions not given). Data needed: US10Y, DXY, Nifty. Testable: yes. Clarity: low.

C. Forecasts to track
- Nifty to struggle at 26,000 while call OI there stays heavy (date not given).
- Midcap Select / Smallcap 100 breakouts to hold above 13,900 and 19,000 respectively.

D. Comment
The 3-consecutive-close breakout plus a "base" stop is a clean, testable filter. It is the best rule from the Zee videos. Max-call-OI-as-resistance is widely believed but often fails on trend days because writers shift strikes, so test it before using it. The US10Y > 5% figure is suspicious and should be verified.

---

### Video 4: Warren Buffett's Most Iconic Interview Ever | Investor Center | 8OcegOGAGIs
Useful: NO. The Gemini notes are empty (no points, blank rule), so there is nothing to analyse. Re-run the summary or the transcript filter for this video.

---

### Video 5: Secrets of Intraday Strategy – VWAP, Pivots, Stochastic RSI – Anish Singh Thakur | Booming Bulls | 8OurAiVyhE4
Useful: PARTLY

A. Key points
1. Three indicators: VWAP, Pivot Points, Stochastic RSI.
2. Best intraday timeframe: 5-minute.
3. Enter only after 10:45 AM, to avoid the early session.
4. Target 1% per trade.
5. VWAP is dynamic S/R: price crossing above VWAP means long; crossing below means short.
6. Pivot levels serve as entry zones (exact distance/band number not given).
7. Stoch RSI > 80 = overbought, < 20 = oversold, used as confirmation.
8. A level reached from below acts as resistance; reached from above, it acts as support.
9. Stop-loss is vague ("nearest swing low"); number not given.

B. Rules
- R5.1 Rule: 5-min long when price crosses above VWAP AND is near a pivot level (S1/P/R1) AND Stoch RSI has recently been < 20 (turning up). Short is the mirror (cross below VWAP, near pivot, Stoch RSI from > 80). Type: intraday. Market: India stocks/indices. Timeframe: 5-min. Entry: on the cross candle close, only after 10:45 IST. Stop: nearest swing low/high (number not given). Exit: +1% target or stop; square off at end of day (time not given). Conditions: time > 10:45; "near pivot" undefined (suggest within 0.2%; untested). Data needed: 5-min OHLCV, daily pivots, Stoch RSI (14,14,3,3 default; params not given). Testable: yes. Claim: none. Clarity: medium.
- R5.2 Rule: No new intraday entries before 10:45 AM. Type: intraday. Market: India. Testable: yes (compare the same signals before and after 10:45). Clarity: high.
- R5.3 Rule: Fixed 1% target per intraday trade. Type: intraday. Testable: yes (as an exit variant). Clarity: high.

C. Forecasts to track: none.

D. Comment
The condition set is partly self-contradictory: by the time price crosses above VWAP, Stoch RSI is rarely still < 20. Test "Stoch RSI crossed up from < 20 within the last N bars" instead. The 10:45 filter and the 1% target are the only concrete numbers, and there is no defined stop, so risk-reward cannot be checked.

---

### Video 6: Future को Option से Hedge करके प्रॉफिट कमायें | LIFT SKILL | AQQyyIvxvoA
Useful: YES

A. Key points
1. Hedge a long future by writing a call (a covered call on futures). Hedge a short future by writing a put.
2. Example (Nifty monthly expiry): Nifty ≈ 16,600; future ≈ 16,600 (heard "1600", transcript may be wrong). View: expiry above 16,600.
3. Strike menu: OTM 17,000 CE = 150; ATM 16,600 CE = 300; ITM 16,200 CE = 600 (heard "16000 200" and price "6", transcript may be wrong; 16,200/600 is consistent with his later math).
4. Downside cushion (no-loss level at expiry): OTM → 150 pts (16,450); ATM → 300 pts (16,300); ITM → 600 pts (16,000).
5. Below the break-even, loss is unlimited. The written call can at most go to 0, so the cushion is capped at the premium received.
6. Choose the strike by how far down you need protection, accepting lower profit (e.g. "take 150 safely rather than 300").

B. Rules
- R6.1 Rule: Long future + short call; pick the strike so that break-even = future price − premium sits at or below your required protection level. Type: futures+options. Market: Nifty/Bank Nifty/stock F&O. Timeframe: monthly expiry. Entry: buy the future and sell the call together. Strike options: OTM (+400 pts, prem 150), ATM (prem 300), ITM (−400 pts, prem 600). Stop: number not given (below break-even, loss is unlimited). Exit: hold to expiry. Conditions: mildly bullish view (expiry ≥ entry). Data needed: historical option chains (premium by moneyness), futures. Testable: yes. Claim: ITM gives the most protection. Clarity: high.
- R6.2 Rule: Mirror for bearish: short future + short put (strike chosen by required upside cushion). Type: futures+options. Same fields as R6.1. Testable: yes. Clarity: high.

Payoff check (per unit, at expiry, entry 16,600)
- OTM 17,000 CE @150: break-even 16,450; max profit 400 + 150 = 550 at ≥ 17,000.
- ATM 16,600 CE @300: break-even 16,300; max profit 300.
- ITM 16,200 CE @600: break-even 16,000; max profit 600 − 400 = 200.

C. Forecasts to track: none (example numbers only).

D. Comment
The strike math is correct, but this is not a hedge in the usual sense. Long future + short call has the same payoff as a short put, so tail risk is unchanged and only cushioned by the premium. The speaker also calls the 150-premium strike "ATM" at one point. A real hedge needs a bought put. The test question is which moneyness gives the best risk-adjusted return on Nifty monthly.

---

### Video 7: Why Gold And Silver Prices Could Look Very Different In A Few Months | CPM Group | Cj_6mDRJ-ug
Useful: PARTLY

A. Key points
1. Recorded Friday 18 September (2026, by weekday), 11:00 AM New York.
2. Gold's share of central-bank monetary reserves: about 9–14% from the early 2000s to 2016–17, about 25% at end of last year, about 30% now. Part of the rise is valuation (USD gains vs other currencies, gold price up).
3. Central-bank gold holdings rose only about 10% over the decade. The speaker calls talk of CBs buying 25–35 Moz/year "nonsense / completely wrong" (a claim that disputes the popular narrative).
4. Real-rate threshold: CPM's level is real interest rates above 3%. At that point investors say they don't need as much gold, and real rates are now approaching it.
5. Inflation references: 14% (1970s/80 episode) vs recent headline 3.4% and core 2.4%.
6. US industrial production: last months +0.1%, +0.2%, +0.2%, 0; about +1.4% YoY. Final products −1% (heard; may be −0.1%, transcript may be wrong); consumer goods +0.1%; business equipment −0.5%; non-industrial supplies −0.2%; construction −0.7%; materials +0.2%.

B. Rules
- R7.1 Rule: When the US real interest rate is > 3%, expect weaker investment demand for gold, so be neutral or underweight. Type: macro. Market: gold (COMEX/MCX/ETFs). Timeframe: months. Entry: real rate crosses above 3% → reduce gold; below → normal allocation. Stop/Exit: number not given. Conditions: real-rate definition not given (test 10Y TIPS yield, and 10Y nominal minus CPI YoY). Data needed: FRED DFII10, DGS10, CPI, gold monthly. Testable: yes. Claim: CPM's 3% threshold. Clarity: medium.
- R7.2 Rule: Measure CB demand by tonnage, not by % of reserves, because the % share is inflated by gold's price and USD moves. Type: other (data hygiene). Testable: yes (compare WGC tonnage vs IMF % share). Clarity: high.

C. Forecasts to track
- Title: gold and silver prices "could look very different in a few months" (direction and level not given), from 18 Sep 2026.
- Real rates approaching above 3% (track the 10Y TIPS yield from Sep 2026).

D. Comment
This counterweight to the "CBs are buying everything" story is valuable, and it conflicts with videos 14, 18 and 19. Weakness: with headline CPI at 3.4%, a 3% real rate needs a nominal yield of about 6.4%, so he must be using a different measure (e.g. TIPS or core). Pin the definition down before testing.

---

### Video 8: The Power of VWAP — The Only Intraday Indicator You Actually Need | Lemonn | ESuRiwdHbHw
Useful: YES

A. Key points
1. VWAP = price average weighted by volume; argued to be better than e.g. a 10-EMA, which just follows prices all day.
2. Above VWAP → longs; below → shorts. The transcript says "below VWAP → long", which is likely a caption error (transcript may be wrong).
3. The 2:00 PM–3:30 PM window: the speaker believes about 90% of traps form then (claim). Don't trade it; observe it and use its range/trend as input for the next day.
4. Setup A: previous day 2:00–3:30 range-bound, next day a sudden move. Look for an M pattern that closes below VWAP → short; stop above the M.
5. Setup B: previous day trended hard into the close (2:00–3:30), next day gaps down. BTST/STBT traders exit in the first 5 minutes, and if no follow-through comes, a strong close back above VWAP → long (trap reversal).
6. A pullback of more than 50% of a big candle followed by chop → range continues (context partial).
7. Book half at 1:1 R:R.
8. Trade ITM options with delta ≈ 0.5 (heard "5556", likely 0.55–0.56): option P/L ≈ index P/L ÷ 2 (50 Nifty pts → about 25 option pts). Small 10–12 pt targets in ITM options.
9. Practise on the index chart, not option charts. Add RSI filters later (params not given).

B. Rules
- R8.1 Rule (range day → M-pattern short): If the previous day's 14:00–15:30 range is narrow ("no move") and today moves sharply, short on an M (double-top) candle that closes below VWAP. Stop above the M high. Book half at 1:1 and trail the rest (trail method not given). Type: intraday. Market: Nifty (ITM options δ≈0.5). Timeframe: 5-min (not stated; assumed from the chart). Entry: close below VWAP after the M pattern. Stop: above the M high. Exit: 50% at 1:1; rest number not given. Conditions: "narrow" range threshold number not given. Data needed: 1/5-min Nifty OHLCV. Testable: partly (narrowness and M pattern need definitions). Claim: none. Clarity: medium.
- R8.2 Rule (late trend + gap trap → VWAP reclaim long): If the previous day trended strongly in 14:00–15:30 and today opens gap-down, wait for the first-5-min BTST/STBT exits, then go long on a strong candle close back above VWAP. The mirror applies for gap-up after a late fall. Type: intraday. Market: Nifty. Entry: strong close above VWAP. Stop: number not given (likely below the reclaim candle). Exit: 50% at 1:1. Conditions: late trend size number not given; gap size number not given. Data needed: intraday OHLCV. Testable: partly. Claim: trapped gap traders fuel the reversal. Clarity: medium.
- R8.3 Rule: No new trades 14:00–15:30 (observe only). Type: intraday. Market: Nifty. Testable: yes. Claim: 90% of traps form then. Clarity: high.
- R8.4 Rule: Use ITM options with delta ≈ 0.5 and size P/L as half of index points. Type: options. Testable: yes (delta check). Clarity: high.

C. Forecasts to track: none.

D. Comment
The new idea is the 14:00–15:30 behaviour as a filter for the next day's setups. It is testable with intraday data once "narrow range" and "strong trend" get numeric definitions (e.g. range < 0.3% or a move > 0.5%). The "below VWAP → long" line contradicts everything else and is probably a caption error.

---

### Video 9: Best Intraday VWAP Trading Strategy | Amarlal Bhatia | Eet1sXyCmbQ
Useful: YES

A. Key points
1. VWAP (also called ATP) example: 10 shares each at ₹100, 101, 102, 103 → total 4,060 / 40 = ₹101.50. The transcript says "460" and "1001.50" (transcript may be wrong; the arithmetic gives 101.50).
2. Use 15-minute candles.
3. Long: the first two 15-min candles (9:15–9:30, 9:30–9:45) are both green and both close above VWAP → buy at the close of the 2nd candle (≈ 9:45).
4. Stop: the lower of the 2nd candle's low and VWAP. Target 1:1 for beginners, later 1:2 or 1:3.
5. Short: two red candles closing below VWAP → short at the 2nd close; stop at the 2nd candle's high (or VWAP, whichever is higher); target 1:1.
6. Avoid: one red + one green; big gap-up/gap-down stocks (gap size number not given); late entry when price is already far from VWAP.
7. Practise on paper or with 1 share before sizing up. Broker margins of 2x–20x are mentioned (no rule attached).
8. Shows examples where the SL was hit, and says no strategy is 100%.

B. Rules
- R9.1 Rule: First-two-15m-candles VWAP long: both green and both close > VWAP → buy at 9:45 close; SL = min(2nd candle low, VWAP); target 1R (test 1R/2R/3R); square off at end of day if neither is hit (EOD time not given). Type: intraday. Market: NSE stocks (cash/futures). Timeframe: 15-min. Entry: close of 9:30–9:45 candle. Stop: min(low2, VWAP). Exit: 1:1 (1:2, 1:3 variants). Conditions: no large gap (threshold number not given; test < 1% / < 2%); skip mixed-colour pairs. Data needed: 15-min OHLCV with session VWAP. Testable: yes. Claim: none (no win-rate given). Clarity: high.
- R9.2 Rule: Short mirror: both red, both close < VWAP → short at 9:45 close; SL = max(2nd candle high, VWAP); target 1R. Type: intraday. Same fields. Testable: yes. Clarity: high.
- R9.3 Rule: If the entry candle is missed and price is "too far" from VWAP, skip the trade. Type: intraday. Conditions: distance number not given. Testable: partly. Clarity: low.

C. Forecasts to track: none.

D. Comment
This is the most mechanical intraday rule in the packet: fixed time, fixed candle condition, defined stop and target, so it is easy to backtest on Nifty 200 stocks. Weaknesses: the gap filter is undefined, and the stop at VWAP after two strong candles can be very tight relative to noise. Test a minimum stop distance (e.g. 0.3%).

---

### Video 10: Gold & Silver Reversing? What To Look For Moving Forward! | Bald Guy Money | FjWbz5GLLMM
Useful: PARTLY

A. Key points
1. Poland added about 25 t of gold in September toward its 700 t target.
2. Silver is "sandwiched" between a $71/oz sell zone (former support) and current support around $55, possibly $60.
3. Gold outperformed silver last week, which is bullish: gold must lead for serious interest in metals.
4. Miners showed relative strength: GDX +1.7% vs gold +1.2% last week.
5. Gold to retest just above $4,300. Breaking above the 50-DMA at about $4,335 (blue line), especially with strength over the next 2 weeks, would make a trend change more credible.
6. RSI made a new local low on the recent dip (context cut; possibly divergence).
7. SIL (silver miners ETF) +2% in 2026, only 27% below its January high, while silver is still 50% below its high. That signals strong sector profitability at current prices.
8. Fundamentals unchanged over the past 9 months: US debt > $40T, projected by some at $50T by Jan 2029. The speaker says the fundamental case is better than at end-2025.
9. US midterm elections on 3 Nov 2026.
10. Sceptical of the "gold revaluation" narrative. $4,000 gold / $60 silver targets were mocked 2 years ago (claim).

B. Rules
- R10.1 Rule: After a gold correction, confirm the trend change only when gold closes above its 50-DMA (≈ $4,335 at the time) and holds strength for the next 2 weeks. Type: positional. Market: gold (spot/futures/GLD). Timeframe: daily. Entry: daily close > 50-DMA, then 2 weeks of holding above it (or enter on the close and confirm). Stop: number not given (e.g. close back below 50-DMA, untested). Exit: number not given. Conditions: prior correction. Data needed: gold daily. Testable: yes. Claim: none. Clarity: medium.
- R10.2 Rule: Miners leading (GDX weekly % > gold weekly %) is a bullish lead signal for metals. Type: swing/macro. Market: GDX/GLD (or Nifty Metal not applicable). Timeframe: weekly. Entry: GDX/GLD ratio rising (threshold number not given). Testable: yes. Claim: miners lead. Clarity: medium.
- R10.3 Rule: A metals rally is healthier when gold leads silver (gold/silver ratio rising early in the up-move). Type: macro. Testable: yes. Clarity: low.
- R10.4 Rule: Silver range map: sell/resistance zone $71; support $55–60. Type: swing. Market: silver. Entry: long near $55–60, short/trim near $71 (implied). Stop: number not given. Testable: partly. Clarity: medium.

C. Forecasts to track
- Gold to retest just above $4,300 and possibly reclaim the 50-DMA (~$4,335) within about 2 weeks of the video (video date not given; it is after Sep 2026 since Poland's September buying is cited).
- US debt $50T by Jan 2029 (third-party projection).
- Silver miners to deliver "very big gains" once silver holds higher levels (no number).

D. Comment
The miners-vs-metal relative-strength lead and the 50-DMA reclaim are simple and testable. The rest is macro narrative. Levels are point-in-time, so recompute the 50-DMA rather than using $4,335.

---

### Video 11: Mukul Agarwal Portfolio Strategy: How He Picks Multibagger Stocks | Trading with dhiman | H0jCGASJg4Y
Useful: YES

A. Key points
1. The strategy is attributed to investor Mukul (Mahavir) Agrawal by a third-party channel.
2. Selection: small-cap; high growth, with YoY revenue and profit growth > 30%; little or no debt (example: ₹300 cr debt on ₹500 cr market cap is bad; no ratio threshold given); promoter holding > 50% or rising.
3. Buy timing has three alternatives: (a) at a support level; (b) the stock is ≥ 50% below its all-time high AND revenue/profit has started growing again; (c) a sudden growth jump of about 50%.
4. Don't sell on a 10–20% drop.
5. Sell triggers: a fraud/scam revealed; revenue/profit falling consistently for 2 years; a government policy that shrinks or ends the business.
6. Examples: a small-cap infra company (heard "Eris Infra Solution", transcript may be wrong) where ₹15 cr was invested for a 1.6% stake; the stock was about 41–50% below its ATH and profit was up 10x. Another stock: ₹686 cr market cap, ₹246 cr prior-year revenue, 27% below ATH, consistent growth.
7. Claims: about 45% CAGR (also says 35%); networth ₹221 cr (Dec 2015) → about ₹7,351 cr; 72 stocks held.

B. Rules
- R11.1 Rule: Screen for small-cap stocks with revenue YoY > 30% AND PAT YoY > 30% AND low debt AND promoter holding > 50% (or rising QoQ). Type: investing. Market: NSE/BSE small caps. Timeframe: multi-year. Entry: at a support level (definition not given) or per R11.2. Stop: none (thesis exits R11.3). Exit: R11.3. Conditions: debt threshold number not given (test D/E < 0.5 or debt/market cap < 20%; untested). Data needed: quarterly financials, shareholding pattern, prices (point-in-time to avoid look-ahead). Testable: yes. Claim: underlies 45% CAGR. Clarity: high.
- R11.2 Rule: "Fallen growth" buy: stock ≥ 50% below its ATH AND revenue/profit turning back up (e.g. latest quarter revenue > prior quarter and YoY positive; exact definition not given). Type: investing. Market: India small caps. Entry: both conditions met. Stop: none given. Exit: R11.3. Data needed: price history, quarterly revenue/PAT. Testable: yes. Claim: Agrawal buys this way (examples at 41–50% below ATH). Clarity: medium.
- R11.3 Rule: Sell only on (a) a fraud/scam, (b) revenue and profit declining for 2 consecutive years, or (c) adverse government policy. Never sell just on a 10–20% price drop. Type: investing. Testable: partly ((b) yes; (a) and (c) need event data). Clarity: medium.
- R11.4 Rule: A sudden revenue/profit growth spike of about 50% YoY is a buy opportunity. Type: investing. Testable: yes. Clarity: medium.

C. Forecasts to track: none.

D. Comment
The criteria are concrete and screenable: 30% growth, >50% promoter, ≥50% off ATH plus turnaround. The CAGR claim is overstated: ₹221 cr → ₹7,351 cr over ~11 years is about 37% CAGR, and it includes fresh capital. Backtests must use point-in-time fundamentals, since the 30% growth filter on small caps has heavy survivorship bias.

---

### Video 12: Gold Prices Hit A Record High On Central Bank Buying | CNBC-TV18 | JI57imKuGsE
Useful: PARTLY

A. Key points
1. Gold up nearly 40% year to date; silver +43% and platinum +55% YTD.
2. Guest: $3,800 is "quite possible" by year-end.
3. Dips toward $3,400 (or $3,300) would be "very well bought" because of sidelined money.
4. CB purchases in H1 were down vs the same period last year, but last year was at or near a record.

B. Rules
- R12.1 Rule: In a CB-driven gold bull market, buy dips to the $3,300–3,400 zone (that period's levels). Type: positional. Market: gold. Entry: $3,300–3,400. Stop: number not given. Exit: $3,800 (year-end target). Testable: partly (one-off). Clarity: medium.

C. Forecasts to track
- Gold ~$3,800 by end of "this year". The year is not stated; the YTD figures suggest 2025, in which case the forecast was exceeded (per video 18, gold +64% in 2025).

D. Comment
News-clip only; little that is generalisable. Its value is as a dated forecast for scoring the guest's accuracy.

---

### Video 13: How to Find Multibagger Stocks? | Bazaar Bites Ep-16 | Sunil Minglani | JkIUT37-0ts
Useful: PARTLY

A. Key points
1. Don't hunt for "lottery" stocks that will 5–7x in 3–4 years.
2. Look for stocks that are already doing well (momentum/quality). Avoid stocks that have never performed and are cheap only in price, e.g. Suzlon, Unitech, JP Associates, where "₹5 became ₹2.50".

B. Rules
- R13.1 Rule: Prefer stocks with existing positive performance (price and business) over low-priced stocks that have never moved. Type: investing. Market: India equities. Entry: positive trailing return (lookback number not given). Stop/Exit: number not given. Data needed: prices, fundamentals. Testable: partly (as momentum vs penny/low-price factor). Claim: none. Clarity: low.

C. Forecasts to track: none.

D. Comment
The filtered transcript holds almost no numbers. The principle amounts to "momentum beats low price", which is well documented but generic.

---

### Video 14: Central Banks Are Buying Gold Like Never Before | Is a Global Economic Crash Coming in 2026? | Dr. Mukul Agrawal (Stock Market Coach) | Jxms2suVBOk
Useful: PARTLY (data-rich, no trading rules). Note: this is a different person from the investor in video 11.

A. Key points
1. Russian assets at Euroclear are frozen indefinitely, with a plan to use about €165 bn for loans to Ukraine. Russia filed a $2 bn suit vs Euroclear in Moscow.
2. Gold has no issuer and no counterparty, unlike currency (demonetisation of 8 Nov 2016 is used as the example).
3. CB buying: Q1 only 57 t; Q2 289 t (+~62% YoY, a record quarter), bought while gold fell ~16% that quarter ("worst quarter since 2013").
4. Poland: 51 t (period unclear), 90 t this year, total 640 t, target 700 t; gold ≈ 28% of reserves. Smaller buyers: Uzbekistan 16 t, Kazakhstan 15 t (gold ≈ 75% of its reserves), Jordan 6 t, Czech Republic 6 t (buying 41 straight months). "Total 2,387 t" was heard but its context is unclear.
5. Survey of 74 central banks: 89% expect world CB gold holdings to rise in 12 months; 74% expect the USD share of their reserves to fall within 5 years.
6. RBI gold held in India rose from about 38% to 77%: Mar 2024 total ~822 t (408 t in India); 100 t moved in May 2024 (largest since 1991); Mar 2025 ~879 t (~511 t in India); Mar 2026 ~880 t (~680 t = 77% in India). 104.23 t (~$8.2 bn) moved Oct 2025–Mar 2026. Also heard "Mar 2026 total 695.3 t, 292.30 t in India" and "Mar 2024 total 794 t", which conflict with the other figures (transcript may be wrong).
7. France moved 129 t out of the NY Fed (Jul 2025–Jan 2026), about 5% of its 2,437 t, in 26 transactions. Netherlands moved 86 t of ~313 t from New York/Ottawa to London; distribution London 32.1%, home 30.8% (heard), NY+Ottawa 18.5%; total 612.4 t ≈ €72.2 bn.
8. US holds 8,133 t. "1,236 t of it at the NY Fed, ~37%" is almost certainly Germany's holding at the NY Fed (transcript/speaker may be wrong). The NY Fed holds about 6,331 t of foreign gold, about 20% of it German.
9. US 30Y yield reached 5.34%, the highest since 2007. The market sees a possible Fed hike in September. Gold went from about $2,650 at end-Dec 2024 to about $4,480 (heard "$265" and "$400"; "+69% in 20 months" implies ≈ $4,480, transcript may be wrong).
10. Old rule broken: high rates should be bad for gold, but both are up. Gold is being bought as insurance, not for yield.
11. US debt $40 T, interest > $1 T/yr; debt held by the public 99% of GDP (FY2025), 101% this year (est.), 120% by 2036 (projection).
12. IMF COFER: USD share 57.13% in Q1 2026, up from 56.42% the previous quarter; > 70% in 2000.
13. Allocation advice: "…to 15%" in bullion (lower bound cut off, likely 10–15%, transcript may be wrong).

B. Rules
- R14.1 Rule: Hold a strategic bullion allocation up to 15% of the portfolio as insurance (lower bound not given), regardless of the rate outlook. Type: investing. Market: gold/silver (ETF, SGB, physical). Timeframe: 10–20 years. Entry: allocate and rebalance (frequency not given). Testable: yes (portfolio backtest with 0/5/10/15% gold). Claim: CBs buy insurance for 10–20 years. Clarity: medium.
- R14.2 Rule: CB buying that accelerates during a gold price fall (e.g. Q2: 289 t while gold −16%) signals strong underlying demand, so buy weakness. Type: macro. Market: gold. Timeframe: quarterly. Entry: quarter with record CB tonnage and negative gold return → long next quarter. Data needed: WGC quarterly CB demand, gold quarterly. Testable: yes (small sample). Clarity: medium.
- R14.3 Rule: The gold–real-yield inverse correlation has broken; don't short gold just because yields are rising. Type: macro. Testable: yes (rolling correlation of gold vs US10Y real yield). Claim: regime change. Clarity: medium.

C. Forecasts to track
- Title: global economic crash in 2026 (no index level or date given; check by 31 Dec 2026).
- Fed may hike in September (market expectation cited; year presumably 2026).
- US debt/GDP 101% this year, 120% by 2036.
- 89% of CBs: global CB gold holdings rise over the 12 months after the survey.

D. Comment
A useful compilation of CB-flow data (India repatriation, France, Netherlands), but several numbers are garbled: the US/Germany NY Fed figure, the RBI March 2026 totals, and gold's price. Verify against the RBI half-yearly report and WGC before using them. The "crash in 2026" headline has no measurable target.

---

### Video 15: Arbitrage Trading: Zero Loss Option Strategy | Trading Chanakya | OFHl5SElqTw
Useful: YES

A. Key points
1. Cash-futures arbitrage on HDFC Bank: lot 550; spot ₹1,681; near-month future ₹1,691 (12 days to expiry, Thursday 31 Oct) → ₹10 spread. Next month (28 Nov, ~40 days) ₹1,701 → about ₹20 total.
2. Buy cash + sell future; the spread converges at expiry, giving locked P/L. Capital for one lot heard as "94,000" (550 × 1,681 ≈ ₹9.25 lakh, transcript may be wrong). Buy-side charges about ₹1,100.
3. Algorithms scan for the stocks with the highest % spread. Crypto cross-exchange arbitrage is also mentioned.
4. Nifty "box-type" arbitrage: Nifty ≈ 24,800–24,850. Short synthetic future (sell 25,000 CE + buy 25,000 PE, December expiry, ~2 months 12 days left) + buy deep ITM 20,000 CE (~₹5,150). Payoff profit at all levels; "POP 100%"; minimum profit about ₹2,400 per lot (≈ 1.8%); margin ₹1.35 lakh. Charges about ₹80 (call) + ₹25 (put) per lot, approximate.
5. Variant with the 21,000 CE (more OI): margin ₹1.12 lakh.
6. Deep ITM strikes are illiquid: use limit orders and pick round strikes with some OI. Hold to expiry and don't trade in and out.
7. A Nifty ETF can replace the deep-ITM call.

B. Rules
- R15.1 Rule: Cash-futures arbitrage: buy stock + sell the same-quantity future when (future − spot)/spot, net of all charges, gives an annualised return above your hurdle; hold to expiry. Type: futures (arbitrage). Market: NSE single-stock F&O. Timeframe: to expiry (12–40 days). Entry: spread ≥ threshold (threshold number not given; example ₹10 on ₹1,681 = 0.59% for 12 days). Stop: none (hedged). Exit: at expiry (or early if the spread converges). Conditions: enough capital for a full lot; dividends/corporate actions checked. Data needed: daily spot and futures closes, charges, risk-free rate. Testable: yes. Claim: "zero loss". Clarity: high.
- R15.2 Rule: Option conversion/box: short synthetic future (sell K CE + buy K PE) + buy deep ITM CE (or ETF) → locked payoff; enter only if the locked profit net of charges and slippage exceeds the risk-free return for the period. Type: options (arbitrage). Market: Nifty long-dated options. Timeframe: ~2–3 months. Entry: example K = 25,000 with 20,000 CE @ ₹5,150; min profit ₹2,400/lot (1.8%); margin ₹1.35 lakh. Stop: none. Exit: at expiry. Conditions: limit orders; strikes with OI. Data needed: option-chain bid/ask history. Testable: yes. Claim: 100% POP. Clarity: high.

C. Forecasts to track: none.

D. Comment
The mechanics are correct, but "zero loss" ignores execution risk (deep-ITM bid-ask spreads, leg slippage), margin changes and tax. The real return is close to the risk-free rate: 1.8% in ~2.4 months ≈ 9% annualised before costs. The single-stock example (0.59% in 12 days ≈ 18% annualised) looks unusually rich, so recheck it; typical Indian cash-futures arb runs at roughly money-market yields.

---

### Video 16: Gold Investing 2026–27: Complete Guide | The Mutual Fund Talk | Ra-K2Oo91_8
Useful: PARTLY

A. Key points
1. Gold has fallen about 15%, and the festive season has started.
2. Predictions range widely: some say ₹5 lakh, others about ₹1 lakh (unit presumably per 10 g; unit not given).
3. 2013–14: jewellery and fabrication demand (share) rose quickly, yet prices didn't rise and actually fell. So jewellery demand is not the price driver.
4. China's central-bank buying aims to back the yuan against de-dollarisation risk.

B. Rules
- R16.1 Rule: Don't use jewellery/fabrication demand growth as a bullish gold signal; investment and CB demand drive price. Type: macro. Market: gold. Timeframe: annual. Testable: yes (WGC demand categories vs annual gold returns). Claim: 2013–14 example. Clarity: medium.
- R16.2 Rule: A ~15% gold correction plus the start of the Indian festive season is a buying window (implied, not stated as a rule). Type: investing. Testable: yes (seasonality: MCX gold returns from Sep/Oct to Dec after a ≥15% drawdown). Clarity: low.

C. Forecasts to track
- Range of third-party gold forecasts: ₹1 lakh to ₹5 lakh (time frame 2026–27 per title; unit not given).

D. Comment
Light content. The jewellery-demand point is a good non-obvious check: price-insensitive demand drivers matter more than retail jewellery.

---

### Video 17: Secret Multibagger Formula | How to Find the Next Big Stock | Investing with Dhan | WVboWW5K8uk
Useful: YES

A. Key points
1. 15–20 min/day or about 1.5–2 hrs/week is enough for screening.
2. ROCE > 20% (25%+ even better). Higher is better because it is the return to both debt and equity holders.
3. Compare PE within an industry, not across sectors (FMCG PE is structurally high). A mango selling at ₹2.5 lakh/kg is used as an analogy for paying any price for quality.
4. Price filter: 6-month return between −100% and −20% (fell ≥ 20%); tightened to −25%. Example: a stock down about 30% in 1 year.

B. Rules
- R17.1 Rule: Quality-at-a-discount screen: ROCE > 20% AND 6-month price return ≤ −20% (stricter: ≤ −25%) AND PE below its industry median (relative PE threshold number not given). Type: investing. Market: NSE/BSE. Timeframe: long-term (holding period not given). Entry: passes the screen (rebalance frequency not given; e.g. semi-annual, untested). Stop/Exit: number not given. Data needed: point-in-time ROCE, PE, industry classification, prices. Testable: yes. Claim: finds future multibaggers. Clarity: high.

C. Forecasts to track: none.

D. Comment
A clean, fully screenable rule that combines quality and short-term reversal. Weakness: the −20% price filter alone can catch deteriorating businesses (value traps), so add an earnings-trend check such as R11.2's turnaround condition.

---

### Video 18: What Central Banks Know That You Don't: The Gold Strategy | War_fault | Wv-K0mFfORw
Useful: PARTLY

A. Key points
1. Gold hit an all-time high of nearly $5,600/oz in January 2026, then fell more than 25%.
2. Gold rose 64% in 2025.
3. 2026 survey: 89% of central banks expect global gold reserves to rise over the next year.
4. About 90% of FX trades involve the dollar.
5. USD share of world FX reserves: about 71% (2001) → 56.7% (mid-2026); euro about 20%, yuan about 2%.

B. Rules
- R18.1 Rule: After a > 25% drawdown from ATH in a structural CB-buying regime, accumulate gold (implied). Type: investing/macro. Market: gold. Entry: drawdown ≥ 25% from ATH. Stop/Exit: number not given. Testable: yes (but few historical episodes). Clarity: low.

C. Forecasts to track
- Global CB gold reserves to rise over the 12 months after the 2026 survey (89% expect).

D. Comment
Pure data recap with no strategy. The 56.7% USD share (mid-2026) slightly conflicts with video 14's 57.13% (Q1 2026), so check against IMF COFER.

---

### Video 19: CENTRAL BANKS BIG PREDICTION ON GOLD, Will Gold Hit $6,000? | GNI – Gold News India | WyCSz_fFVPY
Useful: PARTLY

A. Key points
1. Survey: 61% of central banks believe gold could reach $5,000–6,000/oz by June 2027.
2. CBs holding physical gold: 71% (last year's survey) → 82% (this year).
3. About 30% of CBs plan to increase their gold reserves within 1–2 years.

B. Rules
- None tradable. The survey percentages are sentiment inputs for a macro dashboard (R19.1). Rule: track CB survey results yearly; a rising share planning to increase reserves is supportive for gold. Type: macro. Testable: partly (few data points). Clarity: low.

C. Forecasts to track
- Gold $5,000–6,000/oz by June 2027 (61% of surveyed CBs).
- About 30% of CBs to raise gold reserves within 1–2 years (by ~2027–28).

D. Comment
"30% plan to increase their own reserves" is a different question from "89% expect global holdings to rise" (videos 14 and 18), so don't mix the two.

---

### Video 20: Spot The Ultimate Move – Trap Trading Masterclass | Stock Learners | XHOxOGlaAKw
Useful: PARTLY

A. Key points
1. Uptrend = higher highs and higher lows; downtrend = lower highs and lower lows. Trend labels alone don't give the best entries; the change of character (CHoCH) does.
2. CHoCH in a downtrend: price makes one higher low and then a higher high. This is a "wake-up call" only, so don't enter yet.
3. Wait for a second CHoCH (price may fail once and return to the old pattern; a renewed CHoCH after that confirms). Then enter on a lower timeframe (5 or 15 min) via a pullback: green candle, 9 or 10 EMA, or S/R.
4. Liquidity marking: draw a line at the base from which the big move started. Stops of shorts and the "last hope" of longs sit there. When price returns to that base and prints a hammer, watch for a CHoCH.
5. Targets are the upside liquidity levels (1st, 2nd, 3rd, 4th targets).
6. Claims: a 17 Oct live call on a 1-minute 10:34 "big buyer" candle gave about 1:30–40 risk-reward; a BTC 15-min example moved about 2,500 points; "if the market gives even 50–60% signal of character change, look for a short/long candle".
7. Stops will get hit sometimes, and that's accepted.

B. Rules
- R20.1 Rule: Two-step CHoCH reversal. In a downtrend (LH/LL), the first HL+HH is only a warning. After a second confirmation (repeat CHoCH after a failed retest), go long on a 5/15-min pullback candle (green candle off 9/10 EMA or a support). Stop below the HL. Targets at prior swing highs/liquidity pools. The mirror applies for shorts. Type: intraday/swing. Market: indices, stocks, BTC. Timeframe: higher TF for structure (TF not given), 5/15-min for entry. Entry: pullback candle after the 2nd CHoCH. Stop: below the recent HL (number not given). Exit: liquidity targets 1–4. Conditions: reversal occurs at a marked liquidity base, ideally with a hammer. Data needed: OHLC; swing definition (e.g. fractal of N bars; N not given). Testable: partly (needs an objective swing definition). Claim: RR up to 1:30–40. Clarity: medium.
- R20.2 Rule: Mark the base of the last impulsive move as liquidity; the first return to it with a hammer candle is the reversal zone. Type: swing. Testable: partly. Clarity: medium.

C. Forecasts to track: none.

D. Comment
The "wait for the second CHoCH" filter is the non-standard part and worth testing against a first-CHoCH entry. The 1:30–40 RR claim is cherry-picked from a 1-minute candle. Swing points must be defined mechanically, or results will be hindsight-biased.

---

### Video 21: The Institutional Secret: VWAP Combined With These 3 Indicators | SAHI | ZsIZCuyY2Sw
Useful: YES

A. Key points
1. VWAP reflects volume, i.e. where "smart money" trades; it is compared with EMA crossovers.
2. Example (Sharda Energy, 5-min): short at the confirmation candle close; SL above that candle; target 1:1.
3. VWAP pullback long: a strong bullish candle forming off VWAP, entering mid-candle; SL slightly below VWAP; target the next key level. Then move SL to cost, use a trailing SL, and take extended targets when resistance turns into support.
4. Strategy 1, ORB + VWAP + RSI: Opening Range = 9:15–9:30 high/low. Long needs (a) an ORB breakout with a strong bullish candle, (b) a large gap between price and VWAP, and (c) RSI in the overbought zone. Enter at close; SL at that candle's low; 1:1.
5. Strategy 2, MACD + Supertrend (+ VWAP implied by the title; the 3rd condition was not fully transcribed): long when the MACD line crosses above the signal line AND Supertrend gives a buy. Enter at candle close; SL at the previous candle's low; initial target 1R, or exit when Supertrend turns from green to red.

B. Rules
- R21.1 Rule: ORB momentum long: 5-min candle breaks above the 9:15–9:30 high with a strong bullish body, price well above VWAP, RSI > 70 → buy at close; SL = candle low; target 1R. The mirror applies for shorts. Type: intraday. Market: NSE stocks. Timeframe: 5-min. Entry: close of the breakout candle. Stop: breakout candle low. Exit: 1:1. Conditions: "strong candle" and "far from VWAP" thresholds not given (test body > 60% of range, distance > 0.5%; untested); RSI period and level not given (default 14/70). Data needed: 5-min OHLCV. Testable: yes. Claim: none. Clarity: medium.
- R21.2 Rule: VWAP pullback long: price pulls back to VWAP in an uptrend and prints a strong bullish candle → long; SL just below VWAP; first target the next key level, then move SL to cost and trail. Type: intraday. Timeframe: 5-min. Testable: partly ("key level" undefined). Clarity: medium.
- R21.3 Rule: MACD bullish crossover + Supertrend buy (+ price above VWAP, assumed) → long at candle close; SL = previous candle low; exit at 1R or when Supertrend flips red. Type: intraday. Market: NSE stocks. Timeframe: 5-min. Conditions: MACD (12,26,9 default) and Supertrend (10,3 default) params not given. Testable: yes. Clarity: medium.

C. Forecasts to track: none.

D. Comment
R21.1 combines breakout with "price far from VWAP + RSI overbought". That is pure momentum, and many traders use the same conditions to fade, so it makes a good A/B test against R9.1. The 3rd condition of strategy 2 is missing from the transcript.

---

### Video 22: Why 90% Traders Lose Money in Iron Condor (5 Mistakes) | Ganesh Sharma | _C0bTDm08o0
Useful: YES

A. Key points
1. Example iron condor: Nifty ATM 25,000; sell OTM call (25,100) and buy a further OTM call; sell OTM put (24,900) and buy a further OTM put. Wing width 100 is implied by max loss = 100 − 75.
2. Credits per unit: call sold 80, bought 40; put sold 70, bought 35 → net credit 75. Lot size 65. Max profit 75/unit; max loss 25/unit (illustrative).
3. Mistake 1, removing hedges near expiry: with 1–2 days left, the long wings are sold to save premium. An expiry-day spike to 25,400 means a 300 pt/unit loss vs the planned 25 max, and 300 pts can move in 3–4 minutes.
4. Mistake 2, rolling short strikes closer for extra credit (25,100 → 25,050 and 24,900 → 24,950) when the market looks stable. A news gap-down to 24,800 then hurts more.
5. Mistake 3, late hedging: buying protection only when the short strike is already ATM (market at 25,250), when premium is expensive. Instead pre-define a loss exit, e.g. exit at ₹15/unit loss.
6. Mistake 4, greed: holding for the full 75. Example: +60 one day before expiry turned into −25 on an expiry-day move. The last 10–15% of profit is the high-risk zone, so exit at 70–80% of max profit.
7. Mistake 5 (cut off): about the region beyond the short strike and the break-even.
8. Weekly expiry context.

B. Rules
- R22.1 Rule: Exit an iron condor when 70–80% of max credit is captured (don't hold for the last 10–15%). Type: options. Market: Nifty weekly. Timeframe: weekly expiry. Entry: sell 1-strike-OTM shorts with long wings (width example 100; strike distance number not given). Stop: R22.2. Exit: P/L ≥ 70–80% of max profit, or expiry. Conditions: never remove wings. Data needed: minute-level option prices for Nifty weekly options. Testable: yes. Claim: the last 10–15% is the highest-risk zone. Clarity: high.
- R22.2 Rule: Pre-defined loss exit for an iron condor: close when loss reaches a fixed amount per unit (example ₹15/unit, i.e. 60% of the ₹25 max loss). Don't adjust late with expensive ATM hedges. Type: options. Testable: yes. Clarity: high.
- R22.3 Rule: Never remove the long wings or roll short strikes nearer to the money in the last 1–2 days before expiry. Type: options. Testable: yes (compare expiry-day P/L distributions). Claim: an expiry-day move can be 300 pts in minutes. Clarity: high.

C. Forecasts to track: none.

D. Comment
The process rules (70–80% profit exit, fixed loss exit, keep wings) are concrete and testable. The example payoff (75 credit vs 25 risk on a 100-wide condor) is unrealistic for 1-strike-OTM shorts, so treat it as illustration only. The Nifty lot of 65 reflects the current contract size.

---

### Video 23: Ultimate Trading Wisdom from Rakesh Jhunjhunwala | Radhakishan Damani | Wallstreet Almanack | _ifW6v490ww
Useful: PARTLY

A. Key points
1. A good trader is right on no more than about 40% of trades (claim).
2. Never average down as a trading rule. The only exception is a high-conviction buy (e.g. at 90) with big upside and downside of just 4–5%.
3. Weakness signs: lower tops, lower volume/price.
4. "Strike while the iron is hot", i.e. act when momentum is present.

B. Rules
- R23.1 Rule: No averaging down in trading positions, except when estimated downside from entry is ≤ 4–5% and upside is large (size not given). Type: swing. Market: equities. Testable: partly (compare averaging vs no averaging). Claim: none. Clarity: medium.
- R23.2 Rule: Exit or avoid longs when the stock makes lower tops (lower highs), especially on falling volume. Type: swing. Market: equities. Timeframe: daily (assumed). Entry/Exit: first lower high (swing definition not given). Testable: partly. Clarity: low.
- R23.3 Rule (benchmark claim): a ~40% win rate can be profitable, so judge systems on expectancy, not hit rate. Type: other. Testable: yes (as a check on all systems). Claim: ≤ 40% right. Clarity: medium.

C. Forecasts to track: none.

D. Comment
Only the 4–5% downside condition for averaging is unusual. The rest are well-known maxims.

---

### Video 24: Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook | Verified Investing | _lXDeKz0KQs
Useful: YES

A. Key points
1. Gold uses a Fixed Range Volume Profile (FRVP). A break above the value-area high (VAH) with volume invalidates the range, with a target about $3,450 (or $3,440, just above the highs).
2. A tight stop trailed as soon as the trade is in profit gives about 6.5x–10x R:R (claim).
3. A rejection at the top / VAH → short toward the 200 MA, about 5x R:R.
4. Silver: resistance about $38.00–37.70 (prior consolidation); 14-year high about $39.50; 0.5 Fib at $37.86 (heard "$3786"). A bounce is wanted from the 0.382/0.5 Fib and the hourly 100 MA. It must stay above the 200 MA (≈ $37.65–37.67). Losing the 200 MA is bearish, with a short target about $36.86. Long stop just under $37.50 (heard "37, call it just under 3750"). Second take-profit about $38.68, at the top of the VAH.
5. Gold previous support heard as "2526" (transcript may be wrong; context suggests $3,3xx).
6. CME FedWatch: about 87–88% odds of a September cut.
7. Stay out for 30–60 minutes before an FOMC decision and 1 hour after.
8. Event: US CPI (July) on Tuesday at 8:30 ET is the most market-moving data of the week. Close trades on Friday if you don't hold over the weekend.
9. Tariffs: 25% reciprocal tariff on India effective 1 Aug. Trump threatened higher tariffs on India over Russian oil and 100% secondary tariffs on Russian-oil importers, which supports safe-haven demand for gold and silver.

B. Rules
- R24.1 Rule: FRVP breakout: when gold breaks above the value-area high of the consolidation's volume profile with rising volume → long; tight stop just inside the VAH; trail once in profit; target prior highs (~$3,440–3,450 then). Type: swing/intraday. Market: gold (XAUUSD/COMEX). Timeframe: hourly (assumed). Entry: close above VAH with volume above average (threshold not given). Stop: just below VAH (number not given). Exit: prior highs, trailing. Data needed: intraday price + volume (futures volume). Testable: yes. Claim: 6.5–10x R:R. Clarity: medium.
- R24.2 Rule: VAH rejection → short to the 200 MA (≈ 5x R:R). Type: swing. Market: gold. Timeframe: hourly. Stop: above the rejection high (number not given). Testable: yes. Claim: 5x R:R. Clarity: medium.
- R24.3 Rule: Silver trend filter: long only while price stays above the hourly 200 MA (≈ $37.65 then). A close below → short to the next support (≈ $36.86). On longs, look for bounces at the 0.382/0.5 Fib confluent with the hourly 100 MA; stop under $37.50; TP2 at the VAH ≈ $38.68. Type: swing. Market: silver. Timeframe: 1H. Testable: yes. Clarity: medium.
- R24.4 Rule: No trading from 30–60 min before to 60 min after an FOMC rate decision. Type: other (event filter). Market: gold, all. Testable: yes. Clarity: high.
- R24.5 Rule: Flatten swing trades before the weekend if not intending weekend risk; treat CPI day (8:30 ET) as the main event risk of the week. Type: other. Testable: partly. Clarity: medium.

C. Forecasts to track
- Fed rate cut in September (87–88% FedWatch at recording; year not stated, likely 2025 given the "25% tariff effective Aug 1").
- Gold target about $3,440–3,450 on a VAH breakout; silver toward $36.86 if the 200 MA is lost.

D. Comment
The FRVP value-area breakout/rejection is a concrete, testable framework. The R:R claims (5–10x) depend on very tight stops, so expect a low hit rate. The event blackout window (FOMC ±1 h) is a useful filter for MCX gold too.

---

### Video 25: BIG Gold Buying by Central Banks & China | Gold Price Prediction 2023 | Gold Silver Forecasting | bi1rDrEYb_c
Useful: PARTLY (dated May 2023; all levels historical)

A. Key points
1. News of 5 May 2023: central banks made big purchases in Jan–Mar 2023, and China kept buying continuously.
2. Dollar index: a head-and-shoulders breakdown on the weekly and monthly line charts (close-based), neckline 101.30. Not yet confirmed on the daily. Invalidation above 105.88.
3. Wait for US CPI on 10 May 2023 at 6:00 PM IST before acting on the breakdown.
4. Gold: a large cup-and-handle on the monthly line chart (heard "top and handle", transcript may be wrong), near breakout. Bearish only below $1,977, with downside to $1,935.
5. MCX gold support 59,685 (also said 59,650, an inconsistency). Silver international support $24.50.
6. Gold had been sideways for about 1.5 months.

B. Rules
- R25.1 Rule: Use line-chart (closing-price) patterns on weekly/monthly. Act on a DXY H&S breakdown only when it is also confirmed on the daily close, and wait for the scheduled CPI release; invalidate on a close above the right-shoulder level (105.88 then). Type: macro/swing. Market: DXY → gold/silver. Timeframe: weekly/monthly with daily confirmation. Entry: daily close < neckline (101.30 then) after CPI. Stop: > 105.88. Exit: number not given. Testable: partly (pattern detection). Clarity: medium.
- R25.2 Rule: Gold bullish bias while above $1,977; a break below → $1,935 (May 2023 levels). Type: swing. Testable: historical only. Clarity: high.

C. Forecasts to track (historical, May 2023)
- DXY daily H&S breakdown after 10 May 2023 CPI; gold cup-and-handle breakout. Both can now be scored against history.

D. Comment
The useful method is line-chart (close-only) pattern reading across multiple timeframes with event-gated confirmation. Everything else is stale. Score this channel's past calls before trusting its newer ones.

---

### Video 26: New Volume Indicator | Identify the Next Big Move – Swing Trading | Trading Chanakya | c9SKB-aGB1U
Useful: YES

A. Key points
1. Plain volume bars don't show how unusual a bar is. The TradingView indicator "Simple Volume" (introduced in a Motilal Oswal breakout video; about 14.4k followers) labels candles as Highest Volume in Quarter, Highest Volume in Year, or Highest Volume Ever.
2. IEX example: fell from ₹250 to about ₹210 in one day on strong volume. An HV-in-quarter print appeared around ₹180, and the HV-in-year candle was followed by a further fall toward ₹150 (heard "100 ₹150", transcript may be wrong).
3. The market often "takes the stop-loss" first (a sweep) before the real move.
4. SBI: an HV-in-year candle was followed by about a 9–10% move up.
5. A retest of an old base that had high volume, around 980–990, was followed by about 10% in 2 days.
6. Claim: 10–15–20% momentum comes after such signals. Direction comes from price action; volume is a confirmation only.
7. After a high-volume event, price may also fall within the next 2–4 candles, so direction is not guaranteed.

B. Rules
- R26.1 Rule: High-volume-base retest: mark candles with the highest volume of the quarter/year/ever. When price later returns to that candle's zone (the base) and shows a bullish reaction, go long; SL below the base low (after any stop-sweep); target +10% (claim 10–20%). The mirror applies for shorts. Type: swing. Market: NSE stocks. Timeframe: daily. Entry: bullish reaction candle at the base (reaction definition not given). Stop: below the base / sweep low (number not given). Exit: +10% (claim 10–20%), or 2–10 days (holding period number not given). Conditions: base candle volume = max over the trailing 63/252 sessions/all history. Data needed: daily OHLCV with full history. Testable: yes. Claim: 10% in about 2 days; 9–10% (SBI); 10–20% momentum. Clarity: medium.
- R26.2 Rule: Highest-volume-in-year candle as an event flag: trade in the direction of the close of that candle only after price confirms by breaking its high (long) or low (short). Type: swing. Market: NSE stocks. Timeframe: daily. Entry: break of the HV candle's high/low within N days (N not given). Stop: opposite end of the HV candle. Exit: number not given. Testable: yes. Claim: big moves follow. Clarity: medium.

C. Forecasts to track: none.

D. Comment
Rare-volume labels (quarter/year/ever) give a mechanical, testable definition of a "big" volume event, which is better than eyeballing bars. Weakness: the examples go both ways (IEX fell, SBI rose), so the volume flag alone has no direction. The edge, if any, is in the retest/confirmation step, so backtest R26.1 and R26.2 separately.

---

## 1. Top 10 most promising rules across all videos

1. R9.1 / R9.2 (V9, first-two-15m-candles VWAP): fully mechanical (time, candle condition, stop, target), so it can be backtested immediately on Nifty 200 stocks.
2. R3.1 / R3.2 (V3, 3-consecutive-close breakout with a base stop): simple, generalisable to any index or stock, with a clear invalidation level.
3. R22.1 (V22, iron condor exit at 70–80% of max profit): a concrete, testable management rule for weekly Nifty premium selling.
4. R11.1 + R11.2 (V11, small-cap growth screen plus "≥50% off ATH plus growth resuming"): screenable fundamentals with explicit thresholds (30% growth, >50% promoter).
5. R17.1 (V17, ROCE > 20% plus 6-month return ≤ −20% plus PE below industry): a clean quality-at-a-discount screen; pairs well with R11.2's turnaround filter.
6. R26.1 (V26, retest of a highest-volume-of-quarter/year base): an objective volume definition with a claimed 10% follow-through, easy to test on daily OHLCV.
7. R8.1 / R8.2 (V8, prior-day 14:00–15:30 behaviour as next-day filter plus VWAP): an unusual time-of-day conditioning idea; needs numeric definitions but has potentially real edge.
8. R15.1 (V15, cash-futures arbitrage with an annualised hurdle): low risk and easily measured; useful as a cash-parking benchmark.
9. R7.1 (V7, real rate > 3% = gold headwind): a single macro threshold, testable with FRED data, and it challenges the CB-buying narrative.
10. R1.1 / R1.2 (V1, long banks / short rate-sensitives for 1–2 quarters after RBI hikes): an event study over RBI dates is easy, and the logic is mechanistic (repricing lag).

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_01,-x2k3v8lvPw,"RBI Policy Good or Bad for Markets? Why Banks Gain From Rate Hike | Anil Singhvi","R1.1 After RBI repo hike go long Bank Nifty/banks for 1-2 quarters (NIM expansion)",positional,"India Bank Nifty/bank stocks",3-6 months,"Close of policy day or next open after hike","Thesis break: asset quality/credit cost deterioration (number not given)","After 1-2 quarters or when deposit repricing catches up","Hike announced; strongest if hike > consensus","RBI policy dates/sizes, Bank Nifty & Nifty daily, bank NIMs",yes,"Loans reprice in 2-6 days, deposits lag 3-6 months so NIMs expand",medium
Packet_2026-12-06_01,-x2k3v8lvPw,"RBI Policy Good or Bad for Markets? Why Banks Gain From Rate Hike | Anil Singhvi","R1.2 In hike cycle long Banks vs short/underweight NBFC, Auto, Realty",positional,"India sector indices",cycle (months),"First hike of cycle; sell-on-rise in NBFC/Auto/Realty","Sector breaks above previous major swing high (number not given)","RBI pause or cut signal","Hike cycle active","RBI rate history, sector indices daily",yes,"Banks outperform rate-sensitives in hike cycles",medium
Packet_2026-12-06_01,-x2k3v8lvPw,"RBI Policy Good or Bad for Markets? Why Banks Gain From Rate Hike | Anil Singhvi","R1.3 Buy first test of pre-announced support on policy-surprise day if it holds (Nifty 25457 / BN 62600)",intraday,"Nifty, Bank Nifty",intraday,"Bounce from published support on event day",number not given,number not given,"Event-driven fall into level","Intraday data + analyst's published levels",partly,"Levels held exactly with V-recovery",low
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.1 India VIX > 14 (spike 15.5-16) = avoid aggressive longs/hedge; unwind when < 14",options,"India Nifty",daily,"VIX close > 14",number not given,"VIX close < 14",none,"India VIX daily, Nifty daily",yes,"VIX > 14 signals stress/downside",medium
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.2 Nifty daily close < 22550 -> short to 22175-22325",swing,"Nifty spot/futures",daily,"Daily close < 22550",number not given,"22175-22325","FII selling/crude rising context","Nifty daily",partly,none,medium
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.3 Bank Nifty daily close < 54150 -> short to 52800-53250",swing,"Bank Nifty",daily,"Daily close < 54150",number not given,"52800-53250",none,"Bank Nifty daily",partly,none,medium
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.4 Crude +$4 in short span toward $100 -> hedge/short Indian equities",macro,"Brent/WTI -> Nifty",days,"Crude +$4 within ~5 days approaching $100",number not given,"Crude pulls back/stabilises (number not given)",none,"Brent daily, Nifty daily",yes,none,medium
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.5 FII cash net sell ~Rs 29000-30000 cr in 4 sessions = crash trigger, turn defensive",macro,India equities,days-weeks,"4-day cumulative FII cash sell >= Rs 29000 cr",number not given,number not given,none,"NSE/NSDL FII daily flows",yes,none,medium
Packet_2026-12-06_01,1BHM1tAdajY,"Stock Market Crash: 5 बड़े कारण! Nifty Support & Strategy by Anil Singhvi","R2.6 In panic sell-offs short covering provides bounce liquidity",other,India equities,days,number not given,number not given,number not given,"Panic selling",none,no,"Short sellers are main liquidity providers in panic",low
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.1 Midcap Select: 3 consecutive daily closes > 14350 = breakout; buy dips, hold above 13900-14000",swing,"Nifty Midcap Select",daily,"After 3rd close > 14350, on pullback (size not given)","Daily close < 13900","Daily close < 13900-14000 (no target)",none,"Index daily closes",yes,"Dips above 13900-14000 are routine",high
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.2 Smallcap 100: 3 daily closes > 19400 = breakout; hold while > 19000",swing,"Nifty Smallcap 100",daily,"After 3 closes > 19400","Daily close < 19000","Daily close < 19000",none,"Index daily closes",yes,"Pullbacks above 19000 routine",high
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.3 After big rally pause fresh buying while Brent > $95; buy when crude turns down",investing,"Nifty / Brent",weeks-months,"Crude was > $95 and turns down (definition not given)",number not given,number not given,"Prior large rally (e.g. Nifty +4000 pts)","Brent daily, Nifty daily",yes,"Crude > $95 negatively correlated with Indian equities",medium
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.4 Max call OI strike (26000) = expiry resistance; avoid longs/book profit near it",options,Nifty,expiry week,"No new long near max-call-OI strike",number not given,"Book profit near strike","Weekly/monthly expiry; max call OI at strike","NSE option chain OI history",yes,"Strong hurdle",medium
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.5 Nifty close < 25700 -> weakness to 25350-25525; resistance 25725-25825",swing,Nifty,daily,"Daily close < 25700",number not given,"25350-25525",none,"Nifty daily",partly,none,medium
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.6 Bank Nifty close < 63700 -> weakness to 62950-63250; resistance 63700-64000",swing,Bank Nifty,daily,"Daily close < 63700",number not given,"62950-63250",none,"Bank Nifty daily",partly,none,medium
Packet_2026-12-06_01,7QEzTZLbeNE,"Why Did the Market Fall Today? Crude, FIIs & Nifty 26,000 Hurdle | Anil Singhvi","R3.7 US10Y > 5% and DXY ~105 = headwind; reduce Indian equity risk",macro,"US10Y, DXY -> Nifty",weeks,"US10Y > 5% and DXY ~105",number not given,number not given,"US10Y > 5% may be transcription of 30Y (verify)","US10Y, DXY, Nifty daily",yes,none,low
Packet_2026-12-06_01,8OurAiVyhE4,"Secrets of Intraday Strategy - VWAP PIVOTS STOCHASTIC RSI - Anish Singh Thakur","R5.1 5-min: cross above VWAP + near pivot + Stoch RSI from < 20 -> long (mirror short > 80)",intraday,"India stocks/indices",5-min,"Cross candle close after 10:45 IST","Nearest swing low/high (number not given)","+1% target or stop","Time > 10:45; near pivot undefined","5-min OHLCV, daily pivots, Stoch RSI",yes,none,medium
Packet_2026-12-06_01,8OurAiVyhE4,"Secrets of Intraday Strategy - VWAP PIVOTS STOCHASTIC RSI - Anish Singh Thakur","R5.2 No intraday entries before 10:45 AM",intraday,India,intraday,"Only after 10:45",n/a,n/a,none,"Intraday OHLCV",yes,none,high
Packet_2026-12-06_01,8OurAiVyhE4,"Secrets of Intraday Strategy - VWAP PIVOTS STOCHASTIC RSI - Anish Singh Thakur","R5.3 Fixed 1% target per intraday trade",intraday,India,intraday,n/a,number not given,"+1%",none,"Intraday OHLCV",yes,none,high
Packet_2026-12-06_01,AQQyyIvxvoA,"Future को Option से Hedge करके प्रॉफिट कमायें | F & O Strategies - LIFTSKILL","R6.1 Long future + short call; choose strike so breakeven (fut - premium) meets required protection (OTM 17000@150 BE 16450, ATM 16600@300 BE 16300, ITM 16200@600 BE 16000)",futures,"Nifty/BankNifty/stock F&O",monthly expiry,"Buy future + sell call together at ~16600","Number not given (loss unlimited below breakeven)","Hold to expiry","Mildly bullish (expiry >= entry)","Historical option chains, futures",yes,"ITM call gives most downside cushion",high
Packet_2026-12-06_01,AQQyyIvxvoA,"Future को Option से Hedge करके प्रॉफिट कमायें | F & O Strategies - LIFTSKILL","R6.2 Short future + short put (bearish mirror), strike by required upside cushion",futures,"Nifty/BankNifty/stock F&O",monthly expiry,"Sell future + sell put together","Number not given (loss unlimited above breakeven)","Hold to expiry","Mildly bearish","Historical option chains, futures",yes,none,high
Packet_2026-12-06_01,Cj_6mDRJ-ug,"Why Gold And Silver Prices Could Look Very Different In A Few Months","R7.1 US real rate > 3% -> weaker gold investment demand; neutral/underweight gold",macro,"Gold COMEX/MCX/ETF",months,"Real rate crosses above 3% -> reduce gold",number not given,"Real rate back below 3% (implied)","Real-rate definition not given (TIPS vs nominal-CPI)","FRED DFII10, DGS10, CPI; gold monthly",yes,"CPM 3% real-rate threshold",medium
Packet_2026-12-06_01,Cj_6mDRJ-ug,"Why Gold And Silver Prices Could Look Very Different In A Few Months","R7.2 Measure CB gold demand by tonnage not % of reserves (valuation effect)",other,Gold,annual,n/a,n/a,n/a,none,"WGC tonnage, IMF reserve data",yes,"CB holdings up only ~10% in a decade; 25-35 Moz/yr buying talk is wrong",high
Packet_2026-12-06_01,ESuRiwdHbHw,"The Power of VWAP — The Only Intraday Indicator You Actually Need","R8.1 Prev day 14:00-15:30 range-bound + today sharp move -> short M-pattern close below VWAP; stop above M; half at 1:1",intraday,"Nifty (ITM options delta ~0.5)",5-min (assumed),"Close below VWAP after M pattern","Above M high","50% at 1:1; rest number not given","Narrow-range threshold number not given","1/5-min Nifty OHLCV",partly,none,medium
Packet_2026-12-06_01,ESuRiwdHbHw,"The Power of VWAP — The Only Intraday Indicator You Actually Need","R8.2 Prev day strong trend 14:00-15:30 + today gap down -> after first-5-min BTST exits, long on strong close above VWAP",intraday,Nifty,5-min (assumed),"Strong candle close above VWAP",number not given,"50% at 1:1","Trend size and gap size number not given","Intraday OHLCV",partly,"Trapped gap traders fuel reversal",medium
Packet_2026-12-06_01,ESuRiwdHbHw,"The Power of VWAP — The Only Intraday Indicator You Actually Need","R8.3 No new trades 14:00-15:30; observe for next day",intraday,Nifty,intraday,"No entries 14:00-15:30",n/a,n/a,none,"Intraday OHLCV",yes,"90% of traps form in this window",high
Packet_2026-12-06_01,ESuRiwdHbHw,"The Power of VWAP — The Only Intraday Indicator You Actually Need","R8.4 Trade ITM options delta ~0.5; option P/L ~ index points / 2; 10-12 pt option targets",options,Nifty options,intraday,"ITM strike with delta ~0.55",number not given,"10-12 option points",none,"Option chain with greeks",yes,none,high
Packet_2026-12-06_01,Eet1sXyCmbQ,"Best Intraday VWAP Trading Strategy | Master VWAP Indicator for Day Trading | Amarlal Bhatia","R9.1 First two 15m candles both green and close > VWAP -> buy at 9:45 close; SL min(2nd low, VWAP); target 1R (1:2, 1:3)",intraday,"NSE stocks cash/futures",15-min,"Close of 9:30-9:45 candle","min(2nd candle low, VWAP)","1:1 (variants 1:2, 1:3); EOD square-off time not given","Skip big gaps (size not given); skip mixed colours","15-min OHLCV with session VWAP",yes,none,high
Packet_2026-12-06_01,Eet1sXyCmbQ,"Best Intraday VWAP Trading Strategy | Master VWAP Indicator for Day Trading | Amarlal Bhatia","R9.2 First two 15m candles both red and close < VWAP -> short at 9:45 close; SL max(2nd high, VWAP); target 1R",intraday,"NSE stocks cash/futures",15-min,"Close of 9:30-9:45 candle","max(2nd candle high, VWAP)","1:1","Skip big gaps; skip mixed colours","15-min OHLCV with session VWAP",yes,none,high
Packet_2026-12-06_01,Eet1sXyCmbQ,"Best Intraday VWAP Trading Strategy | Master VWAP Indicator for Day Trading | Amarlal Bhatia","R9.3 If entry missed and price too far from VWAP skip trade",intraday,NSE stocks,15-min,n/a,n/a,n/a,"Distance number not given","15-min OHLCV",partly,none,low
Packet_2026-12-06_01,FjWbz5GLLMM,"Gold & Silver Reversing? What To Look For Moving Forward!","R10.1 Gold trend change confirmed by close above 50-DMA (~$4335 then) and strength over next 2 weeks",positional,"Gold spot/futures/GLD",daily,"Daily close > 50-DMA, hold 2 weeks","Number not given (e.g. close back below 50-DMA)",number not given,"Prior correction","Gold daily",yes,none,medium
Packet_2026-12-06_01,FjWbz5GLLMM,"Gold & Silver Reversing? What To Look For Moving Forward!","R10.2 Miners outperforming gold (GDX % > gold %) = bullish lead for metals",swing,"GDX/GLD",weekly,"GDX/GLD ratio rising (threshold not given)",number not given,number not given,none,"GDX, GLD weekly",yes,"Miners lead metals (GDX +1.7% vs gold +1.2%)",medium
Packet_2026-12-06_01,FjWbz5GLLMM,"Gold & Silver Reversing? What To Look For Moving Forward!","R10.3 Metals rally healthier when gold leads silver",macro,"Gold, silver",weekly,"Gold outperforms silver early in rally",number not given,number not given,none,"Gold, silver weekly",yes,none,low
Packet_2026-12-06_01,FjWbz5GLLMM,"Gold & Silver Reversing? What To Look For Moving Forward!","R10.4 Silver range: support $55-60, sell zone $71",swing,Silver,daily,"Long near $55-60; trim/short near $71 (implied)",number not given,"$71",none,"Silver daily",partly,none,medium
Packet_2026-12-06_01,H0jCGASJg4Y,"Mukul Agarwal Portfolio Strategy: How He Picks Multibagger Stocks","R11.1 Small cap + revenue & PAT YoY > 30% + low debt + promoter > 50% or rising",investing,"NSE/BSE small caps",multi-year,"Passes screen; buy at support (undefined) or per R11.2","None (thesis exits R11.3)","R11.3 triggers","Debt threshold number not given","Point-in-time quarterly financials, shareholding, prices",yes,"Underlies 45% CAGR (computed ~37% from Rs221cr->Rs7351cr in ~11y)",high
Packet_2026-12-06_01,H0jCGASJg4Y,"Mukul Agarwal Portfolio Strategy: How He Picks Multibagger Stocks","R11.2 Buy when stock >= 50% below ATH AND revenue/profit growth resumes",investing,"India small caps",multi-year,"Both conditions met",number not given,"R11.3 triggers","Turnaround definition not given","Price history, quarterly revenue/PAT",yes,"Examples bought ~41-50% below ATH",medium
Packet_2026-12-06_01,H0jCGASJg4Y,"Mukul Agarwal Portfolio Strategy: How He Picks Multibagger Stocks","R11.3 Sell only on fraud, 2 consecutive years of falling revenue/profit, or adverse govt policy; not on 10-20% drop",investing,India equities,multi-year,n/a,"Ignore 10-20% price drops","Fraud news / 2y decline / policy hit",none,"Financials, corporate event news",partly,none,medium
Packet_2026-12-06_01,H0jCGASJg4Y,"Mukul Agarwal Portfolio Strategy: How He Picks Multibagger Stocks","R11.4 Sudden revenue/profit growth spike ~50% YoY = buy opportunity",investing,India small caps,multi-year,"YoY growth jumps to ~50%",number not given,number not given,none,"Quarterly financials, prices",yes,none,medium
Packet_2026-12-06_01,JI57imKuGsE,"Gold Prices Hit A Record High On Central Bank Buying | Commodity Champions | CNBC TV18","R12.1 Buy gold dips to $3300-3400; target $3800 by year-end",positional,Gold,months,"$3300-3400",number not given,"$3800",none,"Gold daily",partly,"Dips will be well bought",medium
Packet_2026-12-06_01,JkIUT37-0ts,"How to Find Multibagger Stocks? Bazaar Bites Episode-16 | Sunil Minglani","R13.1 Prefer stocks already performing over low-priced stocks that never moved",investing,India equities,long-term,"Positive trailing performance (lookback not given)",number not given,number not given,none,"Prices, fundamentals",partly,none,low
Packet_2026-12-06_01,Jxms2suVBOk,"Central Banks Are Buying Gold Like Never Before | Is a Global Economic Crash Coming in 2026?","R14.1 Strategic bullion allocation up to 15% as insurance (lower bound not given)",investing,"Gold/silver ETF, SGB, physical",10-20 years,"Allocate and rebalance (frequency not given)",n/a,n/a,none,"Gold, equity, bond returns",yes,"CBs buying insurance for 10-20 years",medium
Packet_2026-12-06_01,Jxms2suVBOk,"Central Banks Are Buying Gold Like Never Before | Is a Global Economic Crash Coming in 2026?","R14.2 Record CB buying during a gold price fall (289 t while gold -16%) -> buy weakness",macro,Gold,quarterly,"Quarter with record CB tonnage and negative gold return -> long next quarter",number not given,number not given,none,"WGC quarterly CB demand, gold quarterly",yes,"CBs bought record 289 t in worst quarter since 2013",medium
Packet_2026-12-06_01,Jxms2suVBOk,"Central Banks Are Buying Gold Like Never Before | Is a Global Economic Crash Coming in 2026?","R14.3 Gold-yield inverse link broken; do not short gold just because yields rise",macro,Gold,months,n/a,n/a,n/a,"US30Y 5.34% and gold +69% in 20 months together","Gold, US real yields",yes,"Gold now bought as insurance",medium
Packet_2026-12-06_01,Ra-K2Oo91_8,"Gold Investing 2026–27: The Complete Guide to Gold Investment, Prices & Demand","R16.1 Jewellery/fabrication demand growth is not a bullish gold signal",macro,Gold,annual,n/a,n/a,n/a,none,"WGC demand categories, annual gold returns",yes,"2013-14 jewellery demand up while prices fell",medium
Packet_2026-12-06_01,Ra-K2Oo91_8,"Gold Investing 2026–27: The Complete Guide to Gold Investment, Prices & Demand","R16.2 ~15% gold correction + start of festive season = buying window (implied)",investing,"MCX gold",months,"Drawdown >= 15% at festive season start",number not given,number not given,none,"MCX gold daily",yes,none,low
Packet_2026-12-06_01,WVboWW5K8uk,"Secret Multibagger Formula | How to Find the Next Big Stock | Dhan","R17.1 ROCE > 20% AND 6m return <= -20% (stricter -25%) AND PE below industry",investing,"NSE/BSE",long-term,"Passes screen (rebalance not given)",number not given,number not given,"Relative PE threshold not given","Point-in-time ROCE, PE, industry, prices",yes,"Finds future multibaggers",high
Packet_2026-12-06_01,Wv-K0mFfORw,"What Central Banks Know That You Don't: The Gold Strategy","R18.1 Accumulate gold after > 25% drawdown from ATH in CB-buying regime (implied)",investing,Gold,months-years,"Drawdown >= 25% from ATH",number not given,number not given,"Structural CB buying","Gold daily",yes,"Gold fell > 25% after $5600 ATH Jan 2026",low
Packet_2026-12-06_01,WyCSz_fFVPY,"CENTRAL BANKS BIG PREDICTION ON GOLD, Will Gold Hit $6,000?","R19.1 Track annual CB survey; rising share planning to add reserves = supportive for gold",macro,Gold,annual,n/a,n/a,n/a,none,"WGC CB survey history, gold annual",partly,"61% of CBs see $5000-6000 by June 2027",low
Packet_2026-12-06_01,XHOxOGlaAKw,"Spot The Ultimate Move - Trap Trading Masterclass","R20.1 Two-step CHoCH: first HL+HH is warning only; after second confirmation enter 5/15m pullback (green candle, 9/10 EMA, support); SL below HL; targets at liquidity",intraday,"Indices, stocks, BTC","HTF structure + 5/15-min entry","Pullback candle after 2nd CHoCH","Below recent HL (number not given)","Liquidity targets 1-4","Reversal at marked liquidity base, ideally hammer","OHLC; mechanical swing definition (N not given)",partly,"RR up to 1:30-40",medium
Packet_2026-12-06_01,XHOxOGlaAKw,"Spot The Ultimate Move - Trap Trading Masterclass","R20.2 Base of last impulse = liquidity; first return with hammer = reversal zone",swing,"Indices, stocks, BTC",15-min and higher,"Hammer at base",number not given,number not given,none,OHLC,partly,none,medium
Packet_2026-12-06_01,ZsIZCuyY2Sw,"The Institutional Secret: VWAP Combined With These 3 Indicators","R21.1 ORB long: break of 9:15-9:30 high with strong candle + price far above VWAP + RSI overbought -> buy close; SL candle low; 1R",intraday,NSE stocks,5-min,"Close of breakout candle","Breakout candle low","1:1","Strong candle, VWAP distance, RSI params not given","5-min OHLCV",yes,none,medium
Packet_2026-12-06_01,ZsIZCuyY2Sw,"The Institutional Secret: VWAP Combined With These 3 Indicators","R21.2 VWAP pullback long: strong bullish candle at VWAP in uptrend; SL just below VWAP; target next key level; SL to cost then trail",intraday,NSE stocks,5-min,"Strong bullish candle at VWAP","Slightly below VWAP (number not given)","Next key level, then trail","Key level undefined","5-min OHLCV",partly,none,medium
Packet_2026-12-06_01,ZsIZCuyY2Sw,"The Institutional Secret: VWAP Combined With These 3 Indicators","R21.3 MACD cross above signal + Supertrend buy (+ above VWAP assumed) -> long at close; SL prior candle low; exit 1R or Supertrend flips red",intraday,NSE stocks,5-min,"Candle close when conditions met","Previous candle low","1R or Supertrend green->red","MACD/Supertrend params not given","5-min OHLCV",yes,none,medium
Packet_2026-12-06_01,_C0bTDm08o0,"Why 90% Traders Lose Money in Iron Condor (5 Mistakes You Must Avoid)","R22.1 Exit iron condor at 70-80% of max profit",options,Nifty weekly options,weekly expiry,"Sell 1-strike OTM call/put (25100/24900) with long wings (width ~100)","See R22.2","P/L >= 70-80% of max credit or expiry","Never remove wings","Minute-level Nifty weekly option prices",yes,"Last 10-15% of profit is highest-risk zone",high
Packet_2026-12-06_01,_C0bTDm08o0,"Why 90% Traders Lose Money in Iron Condor (5 Mistakes You Must Avoid)","R22.2 Pre-defined loss exit (e.g. Rs 15/unit vs Rs 25 max loss); no late ATM hedges",options,Nifty weekly options,weekly expiry,"Iron condor open","Rs 15/unit loss (example)","Stop or R22.1",none,"Minute-level option prices",yes,"Late hedges at ATM are too expensive",high
Packet_2026-12-06_01,_C0bTDm08o0,"Why 90% Traders Lose Money in Iron Condor (5 Mistakes You Must Avoid)","R22.3 Never remove long wings or roll shorts closer in last 1-2 days before expiry",options,Nifty weekly options,last 1-2 days,n/a,"Keep wings (max loss 25/unit)",n/a,none,"Expiry-day intraday option data",yes,"Expiry-day move can be 300 pts in 3-4 minutes",high
Packet_2026-12-06_01,_ifW6v490ww,"Ultimate Trading Wisdom from Rakesh jhunjhunwala | Radhakishan Damani","R23.1 No averaging down in trading except high conviction with downside <= 4-5%",swing,Equities,days-weeks,"Add only if downside <= 4-5% and large upside",number not given,number not given,none,"Trade logs/price data",partly,none,medium
Packet_2026-12-06_01,_ifW6v490ww,"Ultimate Trading Wisdom from Rakesh jhunjhunwala | Radhakishan Damani","R23.2 Exit/avoid longs on lower tops, especially with lower volume",swing,Equities,daily (assumed),"First lower high",number not given,"Exit on lower top","Swing definition not given","Daily OHLCV",partly,none,low
Packet_2026-12-06_01,_ifW6v490ww,"Ultimate Trading Wisdom from Rakesh jhunjhunwala | Radhakishan Damani","R23.3 Judge systems on expectancy; ~40% win rate can be profitable",other,All,n/a,n/a,n/a,n/a,none,"Backtest results",yes,"Good trader right on <= 40% of trades",medium
Packet_2026-12-06_01,_lXDeKz0KQs,"Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook","R24.1 Gold FRVP: break above value-area high with volume -> long; tight stop; trail; target prior highs (~$3440-3450 then)",swing,"Gold XAUUSD/COMEX",hourly (assumed),"Close above VAH with above-avg volume","Just below VAH (number not given)","Prior highs, trailing",none,"Intraday price + futures volume",yes,"6.5-10x R:R",medium
Packet_2026-12-06_01,_lXDeKz0KQs,"Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook","R24.2 Rejection at VAH -> short to 200 MA",swing,Gold,hourly,"Rejection candle at VAH","Above rejection high (number not given)","200 MA",none,"Intraday price + volume",yes,"~5x R:R",medium
Packet_2026-12-06_01,_lXDeKz0KQs,"Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook","R24.3 Silver: long only above hourly 200 MA (~$37.65); buy 0.382/0.5 Fib + 100 MA bounces; SL < $37.50; TP2 $38.68; below 200 MA short to ~$36.86",swing,Silver,1H,"Bounce at 0.382/0.5 Fib + hourly 100 MA","Just under $37.50","TP2 ~$38.68 (VAH); short target $36.86 if 200 MA lost",none,"Silver hourly OHLCV",yes,none,medium
Packet_2026-12-06_01,_lXDeKz0KQs,"Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook","R24.4 No trading 30-60 min before to 60 min after FOMC decision",other,"Gold, all",event,"Blackout window",n/a,n/a,none,"FOMC calendar, intraday data",yes,none,high
Packet_2026-12-06_01,_lXDeKz0KQs,"Trump Tariffs & Central Bank Buying Boost Bullish Gold Outlook","R24.5 Flatten swing trades before weekend if not holding weekend risk; CPI (8:30 ET) is main weekly event risk",other,"Gold, all",weekly,n/a,n/a,"Close by Friday",none,"Economic calendar, price data",partly,"CPI most market-moving data of week",medium
Packet_2026-12-06_01,bi1rDrEYb_c,"BIG Gold Buying by Central Banks & China | Gold Price Prediction 2023","R25.1 DXY line-chart H&S on weekly/monthly; act only after daily close confirmation post-CPI; invalidate > right-shoulder (105.88)",macro,"DXY -> gold/silver","weekly/monthly + daily","Daily close < neckline (101.30 then) after CPI","Close > 105.88",number not given,"Wait for scheduled CPI (10 May 2023 18:00 IST)","DXY daily/weekly/monthly closes",partly,none,medium
Packet_2026-12-06_01,bi1rDrEYb_c,"BIG Gold Buying by Central Banks & China | Gold Price Prediction 2023","R25.2 Gold bullish while > $1977; break below -> $1935 (May 2023 levels)",swing,Gold,daily,"Bullish bias above $1977","Break below $1977","$1935 on breakdown","MCX support 59685/59650 (inconsistent)","Gold daily 2023",yes,none,high
Packet_2026-12-06_01,c9SKB-aGB1U,"New Volume Indicator | Identify the Next Big Move - Swing Trading","R26.1 Retest of highest-volume-of-quarter/year base with bullish reaction -> long; SL below base/sweep low; target +10%",swing,NSE stocks,daily,"Bullish reaction candle at base (definition not given)","Below base/sweep low (number not given)","+10% (claim 10-20%); holding period not given","Base candle volume = max of trailing 63/252 sessions/all history","Daily OHLCV full history",yes,"~10% in 2 days; SBI ~9-10%; 10-20% momentum",medium
Packet_2026-12-06_01,c9SKB-aGB1U,"New Volume Indicator | Identify the Next Big Move - Swing Trading","R26.2 Highest-volume-in-year candle: trade breakout of its high (long) or low (short) within N days",swing,NSE stocks,daily,"Break of HV candle high/low (N not given)","Opposite end of HV candle",number not given,"Volume flag alone has no direction","Daily OHLCV",yes,"Big moves follow HV candles",medium
```

## 3. Self-check
- Videos covered: 1–26. Video 4 is marked NO (empty notes).
- Numbers kept for every rule; any missing value is marked "number not given". Garbled caption numbers are flagged in V6, V8, V9, V14, V15, V24 and V25.

ALL VIDEOS DONE: 26
