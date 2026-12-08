# Packet_2026-12-05_12 : Answer

Notes on method: all 13 inputs are FILTERED TRANSCRIPTS (no Gemini notes in this packet). Numbers that look like auto-caption errors are written as heard + "(transcript may be wrong)" with the most likely intended value in brackets. "number not given" = the speaker did not state it.

---

### Video 1: Nifty Option Selling Strategies | Golden Goose Strategy | Option Selling Advanced Strategy | IBBM Academy | Dym8mjCV3n4
Useful: YES

A. Key points
1. Instrument: Nifty options. Chart: Nifty 1-day candles.
2. Indicator: Bollinger Band with length changed to 21 (heard "BB 22 ... करूंगा 21", default is 20; transcript may be wrong), std dev heard "212" (most likely length 21, std 2; transcript may be wrong). Upper band, lower band and background hidden; only the middle band (basis) is used. Speaker says SMA 21 can replace it (middle band of BB = SMA of same length).
3. Only one screen check per day: 3:15 PM. Entry and exit time are both 3:15 PM.
4. Signal: daily candle at 3:15 PM below midline = SELL CALL; above midline = SELL PUT.
5. Stop-and-reverse: stay short call until a 3:15 PM close above the midline (then switch to short put), and vice versa. No other trades in between.
6. Expiry ("LEAPS"): quarterly contract of the current quarter. Q1 = March expiry, Q2 = June, Q3 = September, Q4 = December.
7. Strike: multiple of 500 or 1000 (most liquid in long-dated Nifty options), OTM, premium 200 to 350 (in rulebook also "200 to 350/400"); may deviate slightly due to liquidity.
8. Hedge: buy a MONTHLY option on the same side about 2% away from the sold strike (about 500 Nifty points further OTM).
9. Hedge roll: on the 18th of every month into next month's expiry; if the 18th is a holiday, roll one day earlier.
10. Example: 3 Oct signal, sold 26500 CE Dec expiry at 33 (transcript may be wrong; conflicts with the 200 to 350 premium rule, probably 330), hedge bought 27000 CE Oct monthly at 12. Hedge rolled 18 Oct to 27000 CE Nov. Next reversal 25 Nov: switched to put selling.
11. Frequency: about 1 to 2 trades per month, average about 2.
12. No-trade zone during news/events (which events: number not given).
13. Backtest P&L was calculated with 10 lots at old lot size 10 (?) and compared to current lot size 65. Actual points, trades, expenses: number not given (shown on screen only).
14. Margin can be taken against pledged mutual funds/stocks.

B. Rules
- R1.1 Rule: Daily 3:15 PM close of Nifty below SMA21 (BB21 midline) -> sell OTM call of current-quarter expiry; close above -> sell OTM put; always in market, reverse only on opposite 3:15 PM signal. / Type: options / Market: Nifty / Timeframe: daily, positional / Entry: 3:15 PM on day of close crossing midline / Stop: opposite signal (no fixed stop) / Exit: 3:15 PM on opposite signal / Conditions: no trade on news/event days / Data needed: Nifty daily OHLC (or 3:15 PM price), quarterly option prices / Testable: yes / Claim: about 2 trades per month, "very good" quarterly and monthly history (numbers not given) / Clarity: high
- R1.2 Rule: Strike selection: strike multiple of 500 or 1000, OTM, premium 200 to 350 (max about 400). / Type: options / Market: Nifty quarterly options / Timeframe: positional / Entry: at signal / Stop: n/a / Exit: n/a / Conditions: liquidity / Data needed: option chain of quarterly expiries / Testable: yes / Claim: these strikes are highly liquid / Clarity: high
- R1.3 Rule: Hedge with monthly option same type, about 2% (about 500 pts) further OTM than sold strike; roll hedge on the 18th of each month (1 day earlier if holiday). / Type: options / Market: Nifty / Timeframe: monthly roll / Entry: same time as main leg / Stop: n/a / Exit: roll on 18th, close with main leg / Conditions: none / Data needed: monthly option prices / Testable: yes / Claim: none / Clarity: high

C. Forecasts to track: none.

D. Comment: Clean, fully mechanical regime system (SMA21 daily side + short quarterly premium). Weakness: short long-dated option hedged by a short-dated monthly creates a calendar mismatch; on a gap the far hedge may not protect, and between signals there is no hard stop. Midline whipsaws in sideways markets will cause repeated reversal losses; the "33" premium in the example contradicts the 200 to 350 rule.

---

### Video 2: Moving Averages Secrets I Tried 30 Days of 39 & 93 MA Strategy by VisidhaeTech | Visidhae Tech Pvt Ltd | FnhG49asgIo
Useful: PARTLY

A. Key points
1. MA set built only from digits 3 and 9: 3, 9, 39, 93, 393 (simple MAs shown).
2. On the 60-min chart the 9 SMA hugs price; too many trades if used for signals; use 9 as a trailing stop-loss instead.
3. Says on the 60-min chart "these MAs will not work" unless used in combinations (which combinations: number not given; transcript unclear).
4. 39 MA on 30-min with Dow theory: after breakout entry, keep initial SL; when price breaks the first high made after entry, move SL to cost; each further breakout of a new high trails SL up (to the prior swing low). Ignore MA reverse signals until SL hits.
5. Stock selection: check how many times price and MA intersect; few intersections = MA suits the stock. Keep a "Trash" watchlist of stocks where MAs fail and do not trade them. Universe: Nifty 500.
6. 93 MA (single MA): buy signal = 2 lots, sell signal = 1 lot (long bias) because the script's CAGR is 12 to 15%.
7. "Bottom fishing": cover the short when price is far below the MA (distance number not given).

B. Rules
- R2.1 Rule: Use 9 SMA as trailing stop on 60-min chart. / Type: swing / Market: stocks (Nifty 500) / Timeframe: 60-min / Entry: number not given / Stop: close below 9 SMA (long) / Exit: same / Conditions: none / Data needed: 60-min OHLC / Testable: partly / Claim: small stops / Clarity: medium
- R2.2 Rule: 39 SMA on 30-min: enter on breakout in trend; move SL to cost after first post-entry high is broken; trail SL to swing low on each new high breakout; exit only on SL hit. / Type: swing / Market: stocks / Timeframe: 30-min / Entry: breakout above 39 SMA/swing high (exact trigger not given) / Stop: initial number not given; breakeven after first higher-high / Exit: trailing SL / Conditions: price in trend / Data needed: 30-min OHLC / Testable: partly / Claim: none / Clarity: medium
- R2.3 Rule: Filter stocks by low count of price/MA intersections; trade only those; drop the rest to a Trash list. / Type: other / Market: Nifty 500 / Timeframe: any / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: intersection threshold number not given / Data needed: OHLC / Testable: partly / Claim: none / Clarity: low
- R2.4 Rule: 93 SMA crossover: long signals 2 lots, short signals 1 lot for stocks with 12 to 15% CAGR; cover short early when price far below MA. / Type: swing / Market: stocks/index / Timeframe: 30-min / Entry: price crosses 93 SMA / Stop: opposite cross / Exit: opposite cross; shorts covered at large distance (number not given) / Conditions: underlying CAGR 12 to 15% / Data needed: 30-min OHLC / Testable: partly / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: Asymmetric long/short sizing tied to the instrument's long-term drift is a sensible, testable idea. The 3/9 number choice has no logic shown, and the intersection filter is curve-fitting by design (selecting stocks where the MA worked in the past).

---

### Video 3: Volume Based Trading Strategy | Stock Market Intraday Trading | Pushkar Raj Thakur | IuCIjXMX1Ss
Useful: PARTLY

A. Key points
1. Indices have no volume: use Nifty/BankNifty FUTURES chart for volume.
2. Add a moving average on volume (length number not given). Volume above its MA = above-average interest; significantly below = low.
3. Breakouts (S/R, pivot, patterns) on low volume tend to be fake; on above-average volume more reliable.
4. Four price/volume states: price up + volume up = strong; price down + volume up = strong bearish, expect further fall to next support; price up + volume falling below MA = weakening, possible reversal; price down + volume down = weak trend, possible reversal.
5. Low volume = range; rising volume = trend.
6. Candle patterns (e.g., shooting star): check volume at pattern; enter on break of next candle low, SL at pattern high.

B. Rules
- R3.1 Rule: Take S/R or pivot breakouts only if breakout candle volume > volume MA. / Type: intraday / Market: BankNifty/Nifty futures, stocks / Timeframe: intraday (exact TF not given) / Entry: break of level / Stop: number not given / Exit: next support/resistance / Conditions: volume > MA / Data needed: intraday futures OHLCV / Testable: yes / Claim: low volume breakouts are fake / Clarity: medium
- R3.2 Rule: Shooting star with volume at/above average: short on break of next candle's low, SL at shooting star high. / Type: intraday / Market: index futures/stocks / Timeframe: intraday / Entry: break of low / Stop: pattern high / Exit: next support / Conditions: volume >= MA / Data needed: OHLCV / Testable: yes / Claim: none / Clarity: medium
- R3.3 Rule: Rising price with volume dropping below MA = trend weakening, possible reversal (and falling price on falling volume). / Type: intraday / Market: any / Timeframe: any / Entry: none (warning signal) / Stop: n/a / Exit: tighten/exit / Conditions: none / Data needed: OHLCV / Testable: yes / Claim: sign of reversal / Clarity: medium

C. Forecasts: none.

D. Comment: Standard textbook volume reading; nothing new except the practical tip to use futures for index volume. Video 11's data directly contradicts the belief that breakout-day volume is decisive.

---

### Video 4: How to Create Swing Trading Screener | Monthly, Weekly & Daily EMA Setup | Himanshu Arora | K9NLBEaAseM
Useful: YES

A. Key points
1. Three EMAs in ratio about 1:3:10 (heard "1:39", transcript may be wrong): 10/30/100, alternatives 5/15/50 (heard "5 150", transcript may be wrong), 20/50/(third not clear).
2. Screener condition: MONTHLY 10 EMA > 30 EMA and 30 EMA > 100 EMA; same alignment on WEEKLY.
3. Trigger: DAILY 10 EMA crosses above 30 EMA while monthly and weekly are aligned; buy on break of the signal candle's high.
4. Optional tightening condition: 10 EMA above "300" EMA (transcript may be wrong; likely 100) to avoid weak stocks.
5. Intraday version: same logic on 1 hour / 15 min / 5 min.
6. Exit: book first part at 6 to 8% (also said 7 to 9%), trail rest for 15/20/25% (also said 12/15/20%). First target booking is "very important".
7. Example stop: about 4.5% (Mphasis, signal 27 Oct, up 2.5% then stopped at 4.5% loss). Stop method itself not stated; number not given as a rule.
8. Claims (examples): -6% then +45%; -5% then +16% in 28 days, +32% in 76 days, +35% in about 3 months; +27% in about 5 months; a case with 4.5% drawdown not stopping, then +23% in 20 days. "When profit comes it is at least 7 to 10%."

B. Rules
- R4.1 Rule: Buy stock when monthly EMA10>EMA30>EMA100, weekly same, and daily EMA10 crosses above EMA30; entry on break of daily signal candle high. / Type: swing / Market: Indian stocks / Timeframe: daily with monthly+weekly filter / Entry: break of signal candle high / Stop: about 4.5% (from example; rule not stated) / Exit: 6 to 8% partial, trail rest to 15 to 25% / Conditions: optional EMA10 > EMA300 (transcript may be wrong) / Data needed: daily OHLC, resampled weekly/monthly / Testable: yes / Claim: winners at least 7 to 10%; examples 16 to 45% / Clarity: high
- R4.2 Rule: Same 3-EMA alignment intraday on 1h filter and 15m/5m trigger. / Type: intraday / Market: stocks/index / Timeframe: 1h, 15m, 5m / Entry: lower TF EMA10 crosses EMA30 then break of candle high / Stop: number not given / Exit: number not given / Conditions: higher TFs aligned / Data needed: intraday OHLC / Testable: yes / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: Fully screenable multi-timeframe trend filter, easy to backtest on Nifty 500. Weakness: examples are cherry-picked, stop rule is not specified, and monthly 100 EMA needs 8+ years of data (excludes recent listings).

---

### Video 5: Powerful Trade Setup - Moving Average, RSI and Volumes | ACEink by EB Capital | L7r3mG-kxuA
Useful: PARTLY (mostly podcast/life story)

A. Key points
1. Weekly rule: whenever Nifty trades above the PREVIOUS WEEK'S HIGH during the current week, high probability the week closes positive; even higher if it happens on Monday. Example: previous week high 26,000.
2. Curving MA = speed/direction; reliability improves with volume plus 1 to 2 indicator filters (which ones: number not given; title mentions RSI and volume but no settings given).
3. Edge math: 60% win rate with reward:risk slightly above 1:1 is profitable; a bad quarter can drop to 45% without the edge being dead.
4. Position size: after a period of success raise risk capital only in steps of 10 to 20% (e.g., 2 lakh to 2.2/2.4 lakh); do not step back down.
5. Fixed target mindset example: 2% per week; realistic compounding 15 to 16% per year.
6. Tennis stat (decision accuracy 47% -> 51% -> 54%) is an anecdote, not a trading rule.

B. Rules
- R5.1 Rule: If Nifty crosses previous week's high during the week, expect weekly close > previous weekly close (or > weekly open); stronger if crossing happens on Monday. / Type: positional / Market: Nifty / Timeframe: weekly / Entry: on cross of previous week high / Stop: number not given / Exit: Friday close / Conditions: Monday cross = higher probability / Data needed: Nifty daily OHLC / Testable: yes / Claim: "high possibility" (percent not given) / Clarity: high
- R5.2 Rule: Increase risk capital only in 10 to 20% increments after a profitable period; never reduce back. / Type: other / Market: any / Timeframe: n/a / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: profitable period (length not given) / Data needed: own P&L / Testable: partly / Claim: avoids negative spiral / Clarity: medium

C. Forecasts: none dated (26,000 is used as an example level only).

D. Comment: R5.1 is simple and highly testable; note it has a built-in bias (crossing the prior high already means price is up for the week, so measure versus the crossing price, not the week open). "Never reduce size" contradicts standard drawdown risk control.

---

### Video 6: How to do Option Chain Analysis | Nifty 50 Option Chain Reading | Himanshu Arora | MQAIij1H-iQ
Useful: PARTLY

A. Key points
1. Use option chain analysis only on liquid index options (Nifty), not small stocks: OI levels in illiquid chains are not respected.
2. Assumption: institutions (big money) sell options, retail buys; so strikes with large call OI = levels institutions believe will not be crossed.
3. Track the expiry with the most OI/volume; current month until positions shift to next month (expected Monday after the weekend). Example expiry 25 Nov.
4. Columns used for analysis: OI and change in OI only. Volume ignored (resets daily). Delta used only for strategy building. Overall PCR read once.
5. Rising OI on both sides = both sides pulling hard, expect a big move (no tussle).
6. Institution target: above risk-free rate (FD about 6%), happy with 10 to 13% a year at low risk.
7. Live read: biggest call OI 26,200 (58.39 lakh qty added that day) = major resistance; 26,500 (about 25 lakh added) = next resistance. Expiry 2 days after the weekend.

B. Rules
- R6.1 Rule: Strike with highest call OI (and largest OI addition) = resistance; market unlikely to close above it at expiry. / Type: options / Market: Nifty / Timeframe: until expiry / Entry: n/a (level) / Stop: n/a / Exit: n/a / Conditions: liquid index only; most active expiry / Data needed: historical strike-wise OI / Testable: yes / Claim: "chances very high" (percent not given) / Clarity: high
- R6.2 Rule: Switch tracked expiry when OI/volume shifts to next month. / Type: options / Market: Nifty / Timeframe: monthly / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: OI in next expiry > current (threshold not given) / Data needed: OI by expiry / Testable: partly / Claim: none / Clarity: medium

C. Forecasts to track
- Nifty to stay below 26,200 (major) and 26,500 into the 25 Nov expiry. Recording date not given; context (Nifty about 26,000, 25 Nov monthly expiry falling on a Tuesday) suggests Nov 2025. Verify date.

D. Comment: The "sellers are always institutions and always right" assumption is the weak point; OI also reflects hedges and spreads. Still, "expiry close below max call OI strike" is cheap to test with NSE bhavcopy data.

---

### Video 7: MOVING AVERAGE TRADING STRATEGY | GUIDELINES IN HINDI | Eagle Eye Trader | Mg1IgoEm_sU
Useful: PARTLY

A. Key points
1. Heard "210" / "2014" throughout (transcript may be wrong): context shows 200 MA and the pair 200 MA + 20 EMA. Heard "फीड ए / 50%" = 50 EMA (transcript may be wrong).
2. Avoid MA crossovers in range markets.
3. "Price has strong memory": use only an MA that the stock has historically respected as support/resistance; if price never reacted to it, skip the chart.
4. 200 MA = bull/bear line on any timeframe (10 min, 30 min, daily, weekly): above = bullish, below = bearish.
5. Positional: daily chart, add 20 EMA (21 also fine) to 200 MA; buy when 20 EMA is above 200 MA (after price breaks 200 MA with volume, example Mahindra & Mahindra), stop-loss below 200 MA.
6. Intraday: JSW Steel 10-min, 50 EMA; buy on bounce from 50 EMA, SL a little below the MA or below the last pullback low with a buffer (buffer size not given). Do not trail SL tightly with the MA.
7. Range = price consolidating around a flat 200 MA; first wait for range breakout, then use 200 EMA as support.

B. Rules
- R7.1 Rule: Positional buy when daily 20 EMA is above 200 MA after price breaks 200 MA with volume; SL below 200 MA. / Type: positional / Market: stocks / Timeframe: daily / Entry: 20 EMA > 200 MA (cross) / Stop: below 200 MA / Exit: number not given / Conditions: stock historically respected 200 MA; volume on break / Data needed: daily OHLCV / Testable: yes / Claim: none / Clarity: medium
- R7.2 Rule: Intraday buy on bounce from 50 EMA in uptrend; SL below EMA or last pullback low with buffer. / Type: intraday / Market: stocks / Timeframe: 10-min / Entry: bullish candle bouncing off 50 EMA / Stop: below EMA/pullback low (buffer not given) / Exit: intraday close below EMA / Conditions: stock respected that EMA historically / Data needed: 10-min OHLC / Testable: partly / Claim: small SL, big reward / Clarity: medium
- R7.3 Rule: When 200 MA is flat and price ranges around it, no MA trades until range breakout; then use 200 EMA as support. / Type: intraday / Market: stocks / Timeframe: intraday / Entry: range breakout / Stop: below 200 EMA / Exit: number not given / Conditions: flat 200 MA (slope threshold not given) / Data needed: intraday OHLC / Testable: partly / Claim: none / Clarity: low

C. Forecasts: none.

D. Comment: The "only use MAs the stock has respected" filter is the only non-generic idea, but it is look-ahead-prone if not coded carefully. Transcript quality is very poor; parameters are inferred.

---

### Video 8: Market Prediction For Tomorrow || Nifty Levels For Friday | THE BENGAL TRADER | MpVGHuL0fcg
Useful: PARTLY

A. Key points
1. Event: RBI rate decision next day (Friday) at about 10:00 AM. Speaker expects a rate HIKE (not a cut) because inflation is high; mocks the policy mix of high inflation with GDP above 7%.
2. Unchanged or 25 bp outcome: market choppy first, then follow price action; buy when Nifty breaks above trendline and day high.
3. 50 bp hike: very bearish (borrowing cost). If before 10:00 price breaks the level with a strong candle close, wait; if 50 bp is announced, short with a wider stop (size not given). If not 50 bp, the breakdown may be a bear trap.
4. Gap-up above trendline: if it covers PDC (previous day close), small long; hold if it reaches day high; SL near trendline. If news at 10:00 agrees, add on upside.
5. Big gap-up: wait until after 10:00.
6. Gap-down near 25,400 (nearest fair-value-gap fill + bearish engulfing zone): bullish news -> trendline breakout long; bad news -> short from there. Gap-down below 25,400: ignore. Gap-down in the middle: wait until 10:00, avoid chop.
7. Sell zones on flat/small gap-up open: liquidity gap/trendline area; SMA 50 dynamic resistance (timeframe not given); bull trap = candle closes above SMA 50 and next candle closes back below.
8. Gold: about 3,782, expects about $40 down.

B. Rules
- R8.1 Rule: On RBI day, no fresh trades before the 10:00 AM announcement on middle gaps or big gap-ups; trade direction after announcement + level break. / Type: intraday / Market: Nifty / Timeframe: 5 to 15 min (not given) / Entry: after 10:00 break of trendline/day high or low / Stop: trendline / Exit: number not given / Conditions: RBI policy day / Data needed: intraday Nifty, RBI dates / Testable: partly / Claim: pre-10:00 chop / Clarity: medium
- R8.2 Rule: Bull trap short: candle closes above SMA 50, next candle closes back below -> short. / Type: intraday / Market: Nifty / Timeframe: number not given / Entry: close back below SMA50 / Stop: above trap candle high (not stated) / Exit: number not given / Conditions: near trendline/liquidity gap resistance / Data needed: intraday OHLC / Testable: yes / Claim: none / Clarity: medium
- R8.3 Rule: Gap-up that covers PDC above trendline -> small long, hold to day high, SL at trendline. / Type: intraday / Market: Nifty / Timeframe: intraday / Entry: after open above PDC / Stop: trendline / Exit: day high / Conditions: gap-up size small (threshold not given) / Data needed: intraday OHLC / Testable: partly / Claim: none / Clarity: medium

C. Forecasts to track
- RBI to HIKE rates (not cut) at the next policy (video's "tomorrow", a Friday; exact date not given). 50 bp hike = sharp bearish move.
- Nifty 25,400 = key gap-down level for that Friday.
- Gold down about $40 from about 3,782 (time frame: short term, not given).

D. Comment: Scenario mapping around an event with a "wait till 10:00" rule is practical. Levels depend on a hand-drawn trendline, so most of it is not mechanically testable; the gold level 3,782 looks inconsistent with a late-2026 recording (verify).

---

### Video 9: Master the 10 Iron Condor Rules for MAX Profit | Volatility Trading Strategies | OlUy4u81xSo
Useful: YES (US ETFs; adaptable to Nifty/BankNifty)

A. Key points
1. Rule 1: trade only highly liquid broad-index ETFs (S&P 500, Nasdaq, bonds, utilities, real estate, gold), not single stocks; slippage of 2 to 3% on entry and exit kills returns.
2. Rule 2: open iron condors in mid-to-high volatility; calendars in low volatility (IV threshold number not given).
3. Rule 3: no new trades during strong trends up or down (trend measure not given).
4. Rule 4: 45 to 75 DTE (heard "45 to 70 25", transcript may be wrong, = 75), ideal 60 DTE (+/-15). For calendars the near month is 45 to 75 DTE.
5. Rule 5: short strikes at or below 15 delta on both sides, on round 5/0 strikes (example: 16-delta 375 too high so use 13-delta 370 put; 435 call); long strikes = next liquid strike outside (365 put, 440 call, i.e., 5-point wings). Calendars: ATM.
6. Rule 6: size by max loss: 3% of net liquidation value per iron condor (example: 3% = about 8,260, max loss 385 per contract -> 21 contracts); calendars 2% (example 5,507 / 100 / 3.11 debit = 17 contracts).
7. Rule 7: max 3 trades open at once.
8. Rule 8: iron condor stop when premium reaches 1.5x credit (1.15 -> 1.73) and take profit when premium falls to 0.5x credit (1.15 -> 0.58; 0.58 x 21 x 100 = 1,218 dollars). Calendars: stop at -25% of debit (3.11 -> 2.33), target +25% (3.89).
9. Rule 9: mostly filtered out; fragment suggests opening/rolling into another cycle only if there is plenty of time left (details not given).
10. Rule 10: each trade independent; not used to hedge the rest of the portfolio.

B. Rules
- R9.1 Rule: Open iron condor on broad-index ETF with 45 to 75 DTE (ideal 60), short strikes <=15 delta both sides on round strikes, long strikes next liquid strike out. / Type: options / Market: US index ETFs (adapt: Nifty/BankNifty monthly) / Timeframe: 45 to 75 days / Entry: when IV mid-high and no strong trend / Stop: premium = 1.5x credit / Exit: premium = 0.5x credit or stop / Conditions: IV mid/high (threshold not given), no strong trend / Data needed: option chain with delta, IV history / Testable: yes / Claim: none / Clarity: high
- R9.2 Rule: Size each iron condor so max loss = 3% of account; calendars 2%; max 3 open trades. / Type: options / Market: any / Timeframe: n/a / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: none / Data needed: account value, max loss per contract / Testable: yes / Claim: none / Clarity: high
- R9.3 Rule: In low IV use ATM calendar spread instead (near month 45 to 75 DTE); stop -25% of debit, target +25%. / Type: options / Market: US index ETFs / Timeframe: 45 to 75 days / Entry: low IV / Stop: -25% of debit / Exit: +25% of debit / Conditions: low IV (threshold not given) / Data needed: option chain, IV / Testable: yes / Claim: none / Clarity: high

C. Forecasts: none.

D. Comment: Most complete, rule-based system in the packet. Weakness: symmetric 0.5x profit vs 1.5x loss on 15-delta shorts needs a win rate well above 50% after costs; "mid/high volatility" and "strong trend" are undefined. For India use Nifty monthly (not weekly) to match the DTE logic.

---

### Video 10: Swing Trading Strategy Masterclass | DeepDive with examples | Trader's Blue Print EP02 | Sourabh Sisodiya | PqOV-K1VCns
Useful: YES

A. Key points
1. Guest trades cash-only swing (no F&O), daily chart, VCP (volatility contraction pattern, Minervini).
2. Screener (pass ANY one): 1-month gain >= 20%; 3-month gain >= 30%; price within 25% of 52-week high. Gives about 500 stocks to then filter manually.
3. Prefer stocks near 52-week high / all-time high: clean left side, no overhead supply.
4. VCP needs a prior leg up (continuation pattern); do not bottom-fish.
5. Contractions shrink, example: 30 to 31% fall, then 16%, then 5%; volume contracts with price (supply absorbed).
6. Avoid V-shape recovery straight into resistance: let the right side consolidate; the better the consolidation, the better the breakout.
7. Prefer linear, smooth bases (institutional accumulation); skip random/choppy stocks.
8. Location goal: tight stop; either quick SL or quick big move, no sitting 2 to 6 months. Example: SL 2%, move 46% in 5 to 6 days.
9. Buy-stop order placed in advance; screen time 10 to 15 min per day.
10. Do not stop scanning on 2% down days / red markets (claim from study of winners 2015 to 2024).

B. Rules
- R10.1 Rule: Universe = stocks with 1M gain >=20% OR 3M gain >=30% OR within 25% of 52W high. / Type: swing / Market: Indian stocks / Timeframe: daily / Entry: n/a (screen) / Stop: n/a / Exit: n/a / Conditions: any one filter / Data needed: daily closes, 52W high / Testable: yes / Claim: none / Clarity: high
- R10.2 Rule: Buy-stop above pivot of a VCP with at least 3 shrinking contractions (e.g., 31% -> 16% -> 5%) and contracting volume, after a prior uptrend leg, near 52W high; SL below last contraction low (about 2%). / Type: swing / Market: Indian stocks (cash) / Timeframe: daily / Entry: breakout above last contraction high / Stop: below last contraction low (about 2% in example) / Exit: number not given (trailing not stated) / Conditions: prior leg up, no V-shape into resistance, linear base / Data needed: daily OHLCV / Testable: partly / Claim: 2% SL, 46% move in 5 to 6 days (example) / Clarity: medium
- R10.3 Rule: Keep scanning and taking setups on down days (market -2%). / Type: swing / Market: Indian stocks / Timeframe: daily / Entry: per setup / Stop: per setup / Exit: per setup / Conditions: index down day / Data needed: setup log + index returns / Testable: partly / Claim: winners often appear on red days (2015 to 2024 study) / Clarity: medium

C. Forecasts: none.

D. Comment: Solid Minervini-style framework with a concrete screener. "Linear base" and "no V-shape" are discretionary, so only the screener and the contraction count are fully codable; the 46% example is cherry-picked.

---

### Video 11: Fake Breakout ya Real? Breakout Trading Strategy with Volume in Hindi | Derivative Trader Sameer | QbIhJskA3W8
Useful: YES (best data in the packet)

A. Key points
1. Setup: daily chart, about 1-month tight range (floor/ceiling); valid breakout = CLOSE above ceiling, ideally near the day's high.
2. Speaker's study: 216 stocks, 546 breakouts of 1-month tight ranges; 61% closed back inside the range within 5 days.
3. Failure rate: heavy-volume breakouts 52%, light-volume 66% (threshold for "heavy" number not given; cases used 2.2x to 3.7x).
4. Follow-through = price above breakout close 2 days after breakout. Heavy volume + follow-through: 61% higher after 15 days; heavy volume without follow-through: 23%. All breakouts: with FT 56%, without 28%.
5. Volume drying before breakout does not matter: dry 38% vs active 42% went up.
6. Retest of ceiling on quiet vs heavy volume: 57% vs 55% went up; no real difference.
7. Breakdowns (floor broken): 741 found; heavy volume + follow-through 78% lower after 15 days; heavy without FT 40%. Breakdowns were more reliable than breakouts "this year".
8. Heavy breakout volume followed by silence is the most dangerous case (likely sellers distributing).
9. Low-volume breakout can work if next day pulls back on very low volume (0.4x) and holds the ceiling (case: +27.7% in 15 candles).
10. Unreliable contexts: news-gap breakouts (profit booking next day), new year/budget/big-event days when many stocks break out together, F&O stocks in expiry week (pinning).
11. Case numbers: Case 1 range volume 0.6x, breakout +5.6% on 2.3x, next day gap-up 3% on 2.9x, +16% in 15 candles (max 18%). Case 2: range 5% tall, breakout on 3.7x, back inside by day 2, -11.5% in 15 candles, breakout low broken day 3. Case 3: breakout +7.2% on 2.2x, next day 0.8x holding, then +4.3% on 5.5x, +8.1% (max 10.9%). Case 5: breakout on 0.7x, then -3% on 2.2x back in range, -15.8% (max -17%). Case 6: gap-down -8.3% on 4.9x, two days 1.6x, -12.7%.

B. Rules
- R11.1 Rule: Do not buy on breakout day; buy only if 2 days later price is still above the breakout close (follow-through), especially after heavy-volume breakout. / Type: swing / Market: Indian stocks / Timeframe: daily, 15-day hold / Entry: close of day 2 if above breakout close / Stop: back inside range / breakout candle low / Exit: 15 trading days / Conditions: 1-month tight range, breakout close above ceiling near high / Data needed: daily OHLCV / Testable: yes / Claim: heavy+FT 61% up after 15 days vs 23% without; all FT 56% vs 28% / Clarity: high
- R11.2 Rule: Short 1-month-range breakdowns with heavy volume that follow through (price still below breakdown close after 2 days). / Type: swing / Market: Indian stocks (F&O for shorting) / Timeframe: daily, 15 days / Entry: day 2 close below breakdown close / Stop: close back inside range / Exit: 15 days / Conditions: heavy volume on breakdown / Data needed: daily OHLCV / Testable: yes / Claim: 78% lower after 15 days vs 40% without FT / Clarity: high
- R11.3 Rule: Exit/avoid if price closes back inside the range within 2 to 3 days of breakout. / Type: swing / Market: stocks / Timeframe: daily / Entry: n/a / Stop: close inside range / Exit: immediately / Conditions: none / Data needed: daily OHLC / Testable: yes / Claim: 61% of breakouts return inside within 5 days / Clarity: high
- R11.4 Rule: Skip breakouts on news gaps, new-year/budget/major-event days with market-wide breakouts, and F&O stocks in expiry week unless follow-through appears. / Type: swing / Market: stocks / Timeframe: daily / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: event calendar / Data needed: event dates, expiry calendar, breadth / Testable: yes / Claim: less reliable (percent not given) / Clarity: medium
- R11.5 Rule: Pre-breakout volume dry-up and retest volume are NOT useful filters (ignore them). / Type: swing / Market: stocks / Timeframe: daily / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: n/a / Data needed: daily OHLCV / Testable: yes / Claim: 38% vs 42%; retest 57% vs 55% / Clarity: high

C. Forecasts: none.

D. Comment: Rare speaker with sample sizes and a defined follow-through test; the "volume dry-up does not matter" finding contradicts common teaching. Weakness: one year only, no baseline (what % of random stocks are up after 15 days), "heavy volume" and "tight range" thresholds not stated; "up after 15 days" ignores the size of moves.

---

### Video 12: NIFTY 50 BIG MOVE AHEAD? RBI MPC decision | Next Generation Traders | SwXtfiLNTwo
Useful: PARTLY (forecast only)

A. Key points
1. Current RBI repo rate stated: 5.50%.
2. Expects 25 bp HIKE to 5.75%, then hold at that level.
3. Probability claim: 90% hike, 10% hold at 5.50%.

B. Rules
- R12.1 Rule: (Macro forecast, no trade rule) RBI to hike repo 25 bp to 5.75% with 90% probability. / Type: macro / Market: Nifty, rates / Timeframe: next MPC / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: n/a / Data needed: RBI decision / Testable: yes (single event) / Claim: 90% hike / Clarity: high

C. Forecasts to track
- RBI MPC (next decision after the video, date not given; same event as Video 8): repo 5.50% -> 5.75%, probability 90%.

D. Comment: Only a forecast; useful as a check paired with Video 8 (both expect a hike). The 90% figure has no stated source (not derived from OIS/market pricing).

---

### Video 13: Option Chain Analysis Hindi | Open Interest Trading Strategy for Intraday & Option Trading | Neeraj Joshi | UeEChSLQfaQ
Useful: PARTLY (old video, basics)

A. Key points
1. Use NSE option chain, weekly expiry (default) for Nifty; read OI and change in OI.
2. Read OI only on OTM strikes: calls above spot, puts below spot.
3. Highest call OI = resistance; highest put OI = support. Example (Nifty about 17,250): call OI 17,400 = 92,451, 17,500 = 1,11,525 (biggest = major resistance); put OI 17,200 = 19,637 (transcript may be wrong; likely about 1,96,370), 17,100 = 1,10,000 (biggest = major support).
4. Total call OI > total put OI = bearish sentiment (sellers expect no rise).
5. PCR = total put OI / total call OI (OI-based PCR preferred over volume PCR). Heard: PCR 0.7 to 1 = bearish likely to remain bearish (other bands cut; transcript incomplete).
6. Seller needs about 1 to 1.5 lakh margin per lot vs buyer 4,000 to 5,000, so sellers are assumed to be big money.
7. Monthly expiry "last Thursday" is outdated (NSE expiry days have changed).

B. Rules
- R13.1 Rule: Highest OTM call OI strike = resistance, highest OTM put OI strike = support for the current weekly expiry. / Type: options / Market: Nifty / Timeframe: weekly expiry / Entry: n/a (levels) / Stop: n/a / Exit: n/a / Conditions: OTM strikes only / Data needed: strike-wise OI history / Testable: yes / Claim: market will not cross these (percent not given) / Clarity: high
- R13.2 Rule: Total call OI > total put OI (PCR < 1) = bearish bias; PCR 0.7 to 1 in a falling market = bearish continuation. / Type: options / Market: Nifty / Timeframe: intraday/weekly / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: falling price / Data needed: OI PCR history / Testable: yes / Claim: bearish continuation likely / Clarity: medium

C. Forecasts: none current (17,100 to 17,500 levels are historical).

D. Comment: Basic and dated. Same core assumption as Video 6 (sellers = smart money). PCR interpretation is contested (many treat low PCR as contrarian bullish); worth testing both directions.

---

## 1. Top 10 most promising rules

1. R11.1 (V11) 2-day follow-through filter on breakouts: backed by 546-breakout sample, 61% vs 23% gap is large and fully codable.
2. R11.2 (V11) Heavy-volume breakdown + follow-through short: claimed 78% hit rate on 741 cases, best stat in packet.
3. R5.1 (V5) Nifty crossing previous week's high -> positive week (Monday stronger): trivial to test on 20+ years of daily data.
4. R1.1 (V1) Golden Goose SMA21 daily 3:15 PM regime with short quarterly options: fully mechanical, low screen time; test the underlying signal first on Nifty.
5. R4.1 (V4) Monthly+weekly EMA 10/30/100 alignment with daily 10/30 cross: clean screener, multi-timeframe trend filter.
6. R9.1 + R9.2 (V9) Iron condor 45 to 75 DTE, 15-delta shorts, 0.5x/1.5x exits, 3% sizing: complete system, adapt to Nifty monthlies.
7. R10.1 + R10.2 (V10) Momentum screener (20%/1M, 30%/3M, within 25% of 52W high) + VCP: screener part directly testable.
8. R11.4 (V11) Avoid F&O-stock breakouts in expiry week and event days: unusual, specific filter worth quantifying.
9. R6.1 / R13.1 (V6, V13) Max call/put OI strike as expiry ceiling/floor: testable with NSE bhavcopy, useful for option sellers.
10. R2.4 (V2) Asymmetric long/short sizing (2:1) on assets with positive long-term drift: simple risk idea that can be added to any MA system.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_12,Dym8mjCV3n4,"Nifty Option Selling Strategies | Golden Goose Strategy","Daily 3:15 PM close below SMA21 (BB21 midline) = sell OTM call of current-quarter expiry; above = sell OTM put; stop-and-reverse",options,Nifty,"daily, positional","3:15 PM on close crossing midline","opposite signal only","3:15 PM on opposite signal","no trade on news/event days","Nifty daily OHLC/3:15 PM price, quarterly option prices",yes,"about 2 trades per month; good quarterly/monthly history (numbers not given)",high
Packet_2026-12-05_12,Dym8mjCV3n4,"Nifty Option Selling Strategies | Golden Goose Strategy","Strike = multiple of 500/1000, OTM, premium 200 to 350 (max about 400); Q1 March, Q2 June, Q3 Sept, Q4 Dec expiry",options,"Nifty quarterly options",positional,"at signal",n/a,n/a,"liquidity","quarterly option chain",yes,"these strikes are highly liquid",high
Packet_2026-12-05_12,Dym8mjCV3n4,"Nifty Option Selling Strategies | Golden Goose Strategy","Hedge with monthly option about 2% (about 500 pts) further OTM; roll hedge on 18th of month (1 day earlier if holiday)",options,Nifty,"monthly roll","with main leg",n/a,"roll on 18th; close with main leg",none,"monthly option prices",yes,none,high
Packet_2026-12-05_12,FnhG49asgIo,"Moving Averages Secrets 39 & 93 MA Strategy","Use 9 SMA as trailing stop on 60-min chart",swing,"Nifty 500 stocks",60-min,"number not given","close below 9 SMA","same as stop",none,"60-min OHLC",partly,"small stops",medium
Packet_2026-12-05_12,FnhG49asgIo,"Moving Averages Secrets 39 & 93 MA Strategy","39 SMA breakout on 30-min; SL to cost after first post-entry high broken; trail to swing lows on each new high",swing,stocks,30-min,"breakout above 39 SMA/swing high","initial not given; breakeven after first higher high","trailing SL hit","price in trend","30-min OHLC",partly,none,medium
Packet_2026-12-05_12,FnhG49asgIo,"Moving Averages Secrets 39 & 93 MA Strategy","Trade only stocks with few price/MA intersections; move others to Trash list",other,"Nifty 500",any,n/a,n/a,n/a,"intersection threshold not given",OHLC,partly,none,low
Packet_2026-12-05_12,FnhG49asgIo,"Moving Averages Secrets 39 & 93 MA Strategy","93 SMA cross: long = 2 lots, short = 1 lot for scripts with 12 to 15% CAGR; cover short when price far below MA",swing,"stocks/index",30-min,"price crosses 93 SMA","opposite cross","opposite cross; early short cover (distance not given)","underlying CAGR 12 to 15%","30-min OHLC",partly,none,medium
Packet_2026-12-05_12,IuCIjXMX1Ss,"Volume Based Trading Strategy","Take S/R or pivot breakouts only if breakout volume > volume MA; use index futures for index volume",intraday,"Nifty/BankNifty futures, stocks","intraday (not given)","break of level","number not given","next S/R","volume > MA (length not given)","intraday OHLCV",yes,"low volume breakouts are fake",medium
Packet_2026-12-05_12,IuCIjXMX1Ss,"Volume Based Trading Strategy","Shooting star with volume >= average: short on break of next candle low, SL at pattern high",intraday,"index futures/stocks",intraday,"break of next candle low","pattern high","next support","volume >= MA",OHLCV,yes,none,medium
Packet_2026-12-05_12,IuCIjXMX1Ss,"Volume Based Trading Strategy","Price rising on volume falling below MA (or falling on falling volume) = weak trend, possible reversal",intraday,any,any,"none (warning)",n/a,"tighten/exit",none,OHLCV,yes,"sign of reversal",medium
Packet_2026-12-05_12,K9NLBEaAseM,"How to Create Swing Trading Screener | Monthly Weekly Daily EMA","Monthly and weekly EMA10>EMA30>EMA100; daily EMA10 crosses above EMA30; buy on break of signal candle high",swing,"Indian stocks","daily + weekly/monthly filter","break of signal candle high","about 4.5% (example; rule not stated)","book 6 to 8% partial; trail rest to 15 to 25%","optional EMA10 > EMA300 (transcript may be wrong)","daily OHLC resampled weekly/monthly",yes,"winners at least 7 to 10%; examples 16 to 45%",high
Packet_2026-12-05_12,K9NLBEaAseM,"How to Create Swing Trading Screener | Monthly Weekly Daily EMA","Same 10/30/100 EMA alignment intraday on 1h filter with 15m/5m trigger",intraday,"stocks/index","1h, 15m, 5m","lower TF EMA10 crosses EMA30 then candle high break","number not given","number not given","higher TFs aligned","intraday OHLC",yes,none,medium
Packet_2026-12-05_12,L7r3mG-kxuA,"Powerful Trade Setup - Moving Average RSI and Volumes","Nifty crossing previous week high during week = week closes positive; higher odds if on Monday",positional,Nifty,weekly,"cross of previous week high","number not given","Friday close","Monday cross stronger","Nifty daily OHLC",yes,"high possibility (percent not given)",high
Packet_2026-12-05_12,L7r3mG-kxuA,"Powerful Trade Setup - Moving Average RSI and Volumes","Raise risk capital only in 10 to 20% steps after profitable period; never step back down",other,any,n/a,n/a,n/a,n/a,"profitable period (length not given)","own P&L",partly,"avoids negative spiral",medium
Packet_2026-12-05_12,MQAIij1H-iQ,"How to do Option Chain Analysis | Nifty 50 Option Chain Reading","Strike with highest call OI and biggest OI addition = resistance; Nifty unlikely to close above at expiry",options,Nifty,"until expiry","n/a (level)",n/a,n/a,"liquid index only; most active expiry","historical strike-wise OI",yes,"chances very high (percent not given)",high
Packet_2026-12-05_12,MQAIij1H-iQ,"How to do Option Chain Analysis | Nifty 50 Option Chain Reading","Track current expiry until OI/volume shifts to next month",options,Nifty,monthly,n/a,n/a,n/a,"threshold not given","OI by expiry",partly,none,medium
Packet_2026-12-05_12,Mg1IgoEm_sU,"MOVING AVERAGE TRADING STRATEGY | GUIDELINES IN HINDI","Positional buy when daily 20 EMA above 200 MA after price breaks 200 MA with volume; SL below 200 MA",positional,stocks,daily,"20 EMA > 200 MA","below 200 MA","number not given","stock historically respected 200 MA; volume on break","daily OHLCV",yes,none,medium
Packet_2026-12-05_12,Mg1IgoEm_sU,"MOVING AVERAGE TRADING STRATEGY | GUIDELINES IN HINDI","Intraday buy on bounce from 50 EMA; SL below EMA or last pullback low with buffer",intraday,stocks,10-min,"bounce candle off 50 EMA","below EMA/pullback low (buffer not given)","intraday close below EMA","stock respected that EMA historically","10-min OHLC",partly,"small SL big reward",medium
Packet_2026-12-05_12,Mg1IgoEm_sU,"MOVING AVERAGE TRADING STRATEGY | GUIDELINES IN HINDI","Flat 200 MA with price ranging = no MA trades until range breakout; then 200 EMA as support",intraday,stocks,intraday,"range breakout","below 200 EMA","number not given","flat 200 MA (slope not given)","intraday OHLC",partly,none,low
Packet_2026-12-05_12,MpVGHuL0fcg,"Market Prediction For Tomorrow || Nifty Levels For Friday","RBI day: no fresh trades before 10:00 AM announcement on mid gaps/big gap-ups; then trade level breaks in news direction",intraday,Nifty,"intraday (TF not given)","after 10:00 break of trendline/day high or low",trendline,"number not given","RBI policy day","intraday Nifty, RBI dates",partly,"pre-10:00 chop",medium
Packet_2026-12-05_12,MpVGHuL0fcg,"Market Prediction For Tomorrow || Nifty Levels For Friday","Bull trap: candle closes above SMA50, next candle closes back below = short",intraday,Nifty,"number not given","close back below SMA50","above trap high (not stated)","number not given","near trendline/liquidity gap resistance","intraday OHLC",yes,none,medium
Packet_2026-12-05_12,MpVGHuL0fcg,"Market Prediction For Tomorrow || Nifty Levels For Friday","Small gap-up above trendline that covers PDC = small long, hold to day high, SL at trendline",intraday,Nifty,intraday,"after open above PDC",trendline,"day high","small gap (threshold not given)","intraday OHLC",partly,none,medium
Packet_2026-12-05_12,OlUy4u81xSo,"Master the 10 Iron Condor Rules for MAX Profit","Iron condor on liquid broad-index ETF, 45 to 75 DTE (ideal 60), shorts <=15 delta on round strikes, longs next liquid strike out",options,"US index ETFs (adapt Nifty monthly)","45 to 75 days","IV mid/high and no strong trend","premium = 1.5x credit","premium = 0.5x credit","IV and trend thresholds not given","option chain with delta, IV history",yes,none,high
Packet_2026-12-05_12,OlUy4u81xSo,"Master the 10 Iron Condor Rules for MAX Profit","Size each iron condor max loss = 3% of account (calendars 2%); max 3 trades open",options,any,n/a,n/a,n/a,n/a,none,"account value, max loss per contract",yes,none,high
Packet_2026-12-05_12,OlUy4u81xSo,"Master the 10 Iron Condor Rules for MAX Profit","Low IV: ATM calendar spread (near month 45 to 75 DTE); stop -25% of debit, target +25%",options,"US index ETFs","45 to 75 days","low IV","-25% of debit","+25% of debit","IV threshold not given","option chain, IV",yes,none,high
Packet_2026-12-05_12,PqOV-K1VCns,"Swing Trading Strategy Masterclass | Trader's Blue Print EP02","Universe: 1M gain >=20% OR 3M gain >=30% OR within 25% of 52W high",swing,"Indian stocks",daily,"n/a (screen)",n/a,n/a,"any one filter","daily closes, 52W high",yes,none,high
Packet_2026-12-05_12,PqOV-K1VCns,"Swing Trading Strategy Masterclass | Trader's Blue Print EP02","Buy-stop above VCP pivot: 3+ shrinking contractions (e.g., 31% then 16% then 5%), contracting volume, prior leg up, near 52W high; SL below last contraction low",swing,"Indian stocks (cash)",daily,"breakout above last contraction high","below last contraction low (about 2% example)","number not given","prior leg up; no V-shape into resistance; linear base","daily OHLCV",partly,"2% SL, 46% move in 5 to 6 days (example)",medium
Packet_2026-12-05_12,PqOV-K1VCns,"Swing Trading Strategy Masterclass | Trader's Blue Print EP02","Keep scanning and taking setups on down days (index -2%)",swing,"Indian stocks",daily,"per setup","per setup","per setup","index down day","setup log, index returns",partly,"winners often appear on red days (2015 to 2024 study)",medium
Packet_2026-12-05_12,QbIhJskA3W8,"Fake Breakout ya Real? Breakout Trading Strategy with Volume","Buy 1-month tight range breakout only if 2 days later price still above breakout close (follow-through)",swing,"Indian stocks","daily, 15-day hold","day 2 close if above breakout close","close back in range / breakout candle low","15 trading days","close above ceiling near high; heavy volume preferred","daily OHLCV",yes,"heavy+FT 61% up after 15 days vs 23% without; all FT 56% vs 28%; 546 breakouts 216 stocks",high
Packet_2026-12-05_12,QbIhJskA3W8,"Fake Breakout ya Real? Breakout Trading Strategy with Volume","Short heavy-volume 1-month range breakdowns that follow through after 2 days",swing,"Indian F&O stocks","daily, 15 days","day 2 close below breakdown close","close back inside range","15 days","heavy volume (threshold not given)","daily OHLCV",yes,"78% lower after 15 days vs 40% without FT; 741 breakdowns",high
Packet_2026-12-05_12,QbIhJskA3W8,"Fake Breakout ya Real? Breakout Trading Strategy with Volume","Exit if price closes back inside range within 2 to 3 days of breakout",swing,stocks,daily,n/a,"close inside range",immediately,none,"daily OHLC",yes,"61% of breakouts return inside within 5 days; heavy 52%, light 66%",high
Packet_2026-12-05_12,QbIhJskA3W8,"Fake Breakout ya Real? Breakout Trading Strategy with Volume","Skip breakouts on news gaps, new-year/budget/event days with market-wide breakouts, and F&O stocks in expiry week unless follow-through",swing,stocks,daily,n/a,n/a,n/a,"event and expiry calendar","event dates, expiry calendar, breadth",yes,"less reliable (percent not given)",medium
Packet_2026-12-05_12,QbIhJskA3W8,"Fake Breakout ya Real? Breakout Trading Strategy with Volume","Ignore pre-breakout volume dry-up and retest volume as filters",swing,stocks,daily,n/a,n/a,n/a,n/a,"daily OHLCV",yes,"dry 38% vs active 42% up; retest quiet 57% vs heavy 55%",high
Packet_2026-12-05_12,SwXtfiLNTwo,"NIFTY 50 BIG MOVE AHEAD? RBI MPC","RBI to hike repo 25 bp from 5.50% to 5.75% (macro forecast)",macro,"Nifty, rates","next MPC",n/a,n/a,n/a,n/a,"RBI decision",yes,"90% hike, 10% hold",high
Packet_2026-12-05_12,UeEChSLQfaQ,"Option Chain Analysis Hindi | Open Interest Trading Strategy","Highest OTM call OI strike = resistance, highest OTM put OI strike = support for weekly expiry",options,Nifty,"weekly expiry","n/a (levels)",n/a,n/a,"OTM strikes only","strike-wise OI history",yes,"market will not cross (percent not given)",high
Packet_2026-12-05_12,UeEChSLQfaQ,"Option Chain Analysis Hindi | Open Interest Trading Strategy","Total call OI > put OI (PCR <1) = bearish; PCR 0.7 to 1 in falling market = bearish continuation",options,Nifty,"intraday/weekly",n/a,n/a,n/a,"falling price","OI PCR history",yes,"bearish continuation likely",medium
```

## 3.
ALL VIDEOS DONE: 13
