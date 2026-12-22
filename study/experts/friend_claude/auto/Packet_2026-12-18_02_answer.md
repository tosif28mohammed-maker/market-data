# Packet_2026-12-18_02 — Answer

Note: all 15 items are FILTERED TRANSCRIPTS (auto-captions, lines removed). Numbers are kept as heard; doubtful ones are marked "(transcript may be wrong)".

### Video 1: The 3:15 PM BTST Strategy – catch next-day gap-ups | Trading Edge by PhonePe Invest | BbPYLkkWTzs
Useful: YES
A. Key points
1. Nifty return split: overnight (buy 3:29 PM, sell next 9:15 AM open) vs intraday (buy 9:15, sell 3:29). Speaker: of Nifty's ~20,000-point gain "over these years", most came overnight; buying 9:15 and selling 3:29 every day would have lost ~19,000 points (claim; period not stated).
2. Example: 4 Nov close ~23,914, next day gap-up open ~486 points (later called "400 points") (transcript may be wrong).
3. Backtest (Pine script, 15-min chart, buy last candle 3:15/3:29, sell next-day open):
   - First quoted: 730% return, 18% max drawdown.
   - No filter: 949% return, 19% DD, 3,097 trades, profit factor 1.5 (730% vs 949% are two different quotes; settings not explained).
   - Filter "today close > previous day close": still profitable (numbers not given).
   - Filter "close > previous day high": 422% return, DD 13%, fewer trades, PF ~same (1.5).
   - Filter "price > 21 EMA AND close > previous close": PF 2.16, DD 11% (lowest), lower return (number not given). Speaker said "21 DMA" then "21 EMA".
   - Filter "close > previous day high AND > 21 EMA": 378% return, PF 2.1, DD slightly lower.
4. Nifty's own COVID drawdown quoted as ~60% (transcript may be wrong; Nifty fell ~38% in 2020).
5. Costs assumed 0.03% buy + 0.03% sell = 0.06%; leverage 1:4 (Rs 2 lakh capital, Rs 8 lakh exposure).
6. Use F&O stocks/futures, not delivery (STT higher on delivery).
7. Yes Bank (beaten-down stock): no filter 1700% return, 58% winning trades; PF 2.7 (filter combination for 2.7 unclear).
B. Rules
- R1 Nifty futures BTST, no filter: buy at 15:29 (or 15:15 candle close), sell next-day 9:15 open. Type futures / Market Nifty futures / TF daily (close→next open) / Stop none / Exit next open / Data daily O,C (or 15-min) / Testable yes / Claim 949%, DD 19%, 3,097 trades, PF 1.5 / Clarity high.
- R2 Same, only if today's close > previous close. Testable yes / Clarity high.
- R3 Same, only if today's close > previous day high. Claim 422%, DD 13% / Testable yes / Clarity high.
- R4 Same, only if close > 21 EMA AND close > previous close. Claim PF 2.16, DD 11% / Testable yes / Clarity high.
- R5 Same, only if close > previous day high AND close > 21 EMA. Claim 378%, PF 2.1 / Testable yes / Clarity high.
- R6 Apply R1-R5 to F&O stock futures (even downtrending stocks like Yes Bank). Claim Yes Bank 1700%, 58% win / Testable yes / Clarity medium.
C. Forecasts: none.
D. Comment: Directly testable with our daily open/close data on Nifty, Sensex and every F&O stock — top candidate. Weakness: returns use 1:4 leverage and compounding; 730% vs 949% inconsistency; check whether close-to-open edge survived after 2020-2021 (regime change).

### Video 2: Best Intraday Strategy (Easy & Profitable) – ORB variant | Tanisha Garg | CIjoIQwEbXE
Useful: YES
A. Key points
1. Standard ORB: mark first candle (15, 30 or 60 min) high/low; enter on candle close beyond; SL = other side of range, or better the low of the breakout candle minus 1-2 points buffer.
2. Her variant: use only special first 15-min candles (9:15-9:30):
   - Green "bald top" (high ≈ close, within 1-2 points) → only long trades that day.
   - Red "bald bottom" (low ≈ close, within 1-2 points) → only short trades.
   - Examples rejected: high 25,944 vs close 25,939 (5 pts); high 26,044 vs close 26,040 (4-4.5 pts). Accepted: high 25,775 vs close 25,774; red candle low = close 25,655.
3. After marking, switch to 5-min; enter at close of any 5-min candle closing above the 15-min high (long) or below the low (short) – any time in the day.
4. SL: low (high for shorts) of the breakout 5-min candle; target at least 1:3.
5. Re-entry allowed after SL if another 5-min close beyond the level appears.
6. Large breakout candle (40-50 points between entry and candle low) – handling mentioned but cut from transcript.
B. Rules
- R1 Bald-top long: first 15-min candle green with (high - close) ≤ 2 points → buy at close of first later 5-min candle that closes above that 15-min high; SL breakout-candle low - 1-2 pts; target 3R; re-entry allowed. Type intraday / Market Nifty (test BankNifty, stocks with % tolerance) / TF 15-min + 5-min / Data 5-min OHLC / Testable yes / Clarity high.
- R2 Bald-bottom short: first 15-min candle red with (close - low) ≤ 2 points → sell at close of first 5-min candle closing below that low; SL breakout-candle high + 1-2 pts; target 3R. Testable yes / Clarity high.
- R3 Standard ORB (first 15/30/60-min range, close beyond, SL breakout-candle extreme). Testable yes / Clarity high.
C. Forecasts: none.
D. Comment: The "bald candle" day filter is new and codable; 2-point tolerance on Nifty should be converted to % (e.g., ≤0.01%) for other instruments. Few trading days will qualify — sample size risk.

### Video 3: 9/20 EMA Strategy Secret – how pros use EMA | Price Lesson हिंदी | Ekdc3QsUZVU
Useful: PARTLY
A. Key points
1. 9 EMA and 20 EMA ("920 EMA" in captions = 9 & 20) used as dynamic support/resistance.
2. 9 EMA crossing below 20 EMA = possible downside reversal.
3. Buy: price above 9/20 EMA, pulls back to them, bullish signal candle at EMA support; SL below signal-candle low; first target 1:2, trail rest.
4. Confirmation: next candle must break the signal candle (above high for buys, below low for sells); otherwise no trade.
5. Trade only with structure (HH/HL above EMAs; LH/LL below); no counter-trend reversal trades.
6. Target at recent support/swing; book 50% there; trail rest while price stays on the right side of 9/20 EMA.
B. Rules
- R1 Long pullback: close > 9 & 20 EMA with HH/HL; pullback touches 9/20 EMA; bullish candle; enter when next candle breaks its high; SL signal-candle low; 50% at 2R or recent swing, trail rest until close below 9/20 EMA. Type swing/intraday / Market Nifty, stocks / TF not given (test 5-min, 15-min, daily) / Data OHLC / Testable yes / Clarity medium ("bullish signal candle" not defined).
- R2 Short mirror below 9/20 EMA with LH/LL. Testable yes / Clarity medium.
- R3 Confirmation filter: skip signal if next candle does not break signal-candle extreme. Testable yes / Clarity high.
C. Forecasts: none.
D. Comment: Common EMA-pullback idea; the useful part is the "next candle must break signal candle" confirmation and the no-counter-trend rule. Timeframe missing.

### Video 4: Multibagger stocks till 2035? Portfolio strategy | Stock 4 Retail (Umesh) | KkqxjtRCWXA
Useful: PARTLY
A. Key points
1. Look for long-term charts with higher highs/higher lows; invest during declines when valuation becomes good.
2. Example metrics shown (company names not in transcript): ROE 15%, ROCE 15%, dividend yield 0.56%, D/E 0.52, Piotroski 5, 7-yr sales growth 15%, promoter ~78% (2023), public 14%, FII+DII 6-7%; another: ROE 21%, ROCE 27%, DY 1.13%, sales growth 10-15% last 4-5 yrs, AI-led pipeline ~280 million; another: ROE 27%, ROCE 37%, DY 0.99%, 7-yr sales growth 24%; another: ROE 19%, ROCE 24%, DY 0.53%, 7-yr sales growth 18%.
3. Screen: 5-yr avg sales growth ≥ 15%; 5-yr profit growth ≥ 12%; 5-yr avg ROCE > 15%; promoter holding ≥ 40-45%; no promoter pledge; change in promoter holding over last 3 yrs less than 3-4% (direction unclear) (transcript may be wrong); prefer small market cap (RVNL at Rs 19 example).
4. One stock quoted with ~1445% return (unnamed, claim).
B. Rules
- R1 Fundamental multibagger screen: 5-yr sales CAGR ≥ 15%, 5-yr profit CAGR ≥ 12%, 5-yr avg ROCE > 15%, promoter ≥ 40%, pledge = 0, promoter change (3 yr) < 3-4%, small mcap. Type investing / Market NSE/BSE all / TF annual / Entry when passes screen + price dip (dip size not given) / Stop number not given / Exit number not given / Data fundamentals history, shareholding / Testable yes (point-in-time fundamentals needed) / Clarity medium.
- R2 Buy dips in stocks with long-term HH/HL structure (monthly). Testable partly (dip definition not given) / Clarity low.
C. Forecasts: Title implies multibaggers by 2035 (no specific stock/target in transcript).
D. Comment: Screen thresholds are concrete and testable; beware survivorship and look-ahead bias (must use fundamentals as known at the time).

### Video 5: VWAP Trading Strategy – how smart money trades | Learn To Trade | LUXdr4ow38A
Useful: PARTLY
A. Key points
1. VWAP = price-volume weighted average of the day; speaker says it equals volume-profile POC (not strictly true — POC is highest-volume price).
2. MA weights each candle equally; VWAP weights high-volume prices more.
3. Claim: smart money accumulates below VWAP and sells above.
4. VWAP slope: price rising with flat VWAP = weak participation; steep VWAP = strong volume.
5. Enter only after clear breakout/breakdown; downtrend = LH/LL below VWAP.
6. Setup "multiple high failure": rejection near VWAP, no follow-through, repeated failure to close above high, then fall.
7. Setup "climax": exhaustion/extreme volume big candle; do NOT buy the VWAP pullback after a climax — claim it works only 2-3 times out of 10; wait for a new trend/breakout; breakdown below climax-candle low confirms.
B. Rules
- R1 After an intraday climax bar (volume extreme; threshold not given), skip VWAP-pullback longs; claim 2-3/10 success. Type intraday / Market Nifty, stocks / TF 5-min (not stated) / Data intraday OHLCV / Testable yes (define climax e.g. volume > 3x average) / Claim 20-30% win / Clarity medium.
- R2 Short after multiple failed highs near VWAP and break below climax-candle low. Testable partly / Clarity low.
- R3 Trend filter: shorts only when price below VWAP with LH/LL; longs only above with HH/HL. Testable yes / Clarity medium.
C. Forecasts: none.
D. Comment: Only the "no VWAP pullback after climax" claim (2-3/10) is new and testable; rest is generic VWAP description.

### Video 6: How High Are Private Equity Returns? | Patrick Boyle | NUdScOXzWsg
Useful: PARTLY
A. Key points
1. Claimed PE outperformance of ~3%/yr over public equity mostly came 20+ years ago; last 20 years ~1%/yr after fees.
2. PitchBook data: PE stopped beating S&P 500 ~15 years ago.
3. 2014 Oxford paper: MSCI ACWI is wrong benchmark (US ~50% weight; PE ~80% US); vs levered small/value indices, average buyout fund underperforms by 3.1%/yr.
4. By March 2024 PE annual IRR fell below 10% while S&P 500 returned 30% in the same period.
5. Claim "PE returns 50% more than public equity" (Tony Robbins) is inaccurate.
6. IRR inflated by bridge loans delaying capital calls (WSJ 2018).
7. Early LBO returns helped by interest tax shield and General Utilities doctrine (≥80% acquisitions); repealed by 1986 Tax Reform Act.
8. PE portfolios are like levered small-cap equity; a 25% market fall likely means an equal or bigger fall in true value.
B. Rules
- R1 Benchmark PE/AIF/PMS/unlisted products against levered small-cap value index, not broad index; avoid if excess return < fees. Type investing / Market India AIF/PMS, PE-backed IPOs / TF annual / Data fund returns, small/value index / Testable partly / Claim buyout underperforms 3.1%/yr vs right benchmark / Clarity medium.
C. Forecasts: none.
D. Comment: Useful scepticism when evaluating PMS/AIF or "pre-IPO" offers; not a trading rule.

### Video 7: Rakesh Jhunjhunwala in conversation with Mihir Bhatt | Mihir Bhatt | ONDfRmHRbeU
Useful: PARTLY (mostly life story; captions very garbled)
A. Key points
1. Reasons he bet on a bullish Budget: (a) extreme fear, (b) market technically very oversold, (c) very bearish atmosphere in the last 5-6 days before the Budget.
2. Hedged on Budget morning out of fear and lost on the hedge (anecdote, no number usable) (transcript may be wrong).
B. Rules
- R1 Contrarian pre-Budget long: if Nifty is oversold and falling in the 5-6 sessions before Union Budget, buy before Budget. Type swing / Market Nifty, Sensex / TF daily / Entry close 1 day before Budget if 5-6 day return negative (oversold threshold not given, e.g., RSI) / Stop number not given / Exit number not given (test 1, 5, 20 days after) / Data Budget dates since 1990s, Sensex daily / Testable yes / Clarity low.
C. Forecasts: none.
D. Comment: Single-anecdote rule but cheap to test on ~30 Budget events; small sample.

### Video 8: 90% intraday traders pick the wrong ORB timeframe (6-year backtest) | Trading Edge by PhonePe Invest | YdQOakZD9IA
Useful: YES
A. Key points
1. ORB first candle on 5, 15 or 60-min (9:15-9:20 / 9:15-9:30 / 9:15-10:15).
2. Entry on candle close beyond range; SL = opposite end of the range; exit 3:15 PM (or 3:00 PM).
3. Three entry types tested: direct breakout, retest of the range edge after breakout, reversal (fade after failed breakout, opposite direction).
4. Data: Nifty, July 2020 onward (~6 years); raw points, no costs.
5. 60-min results: direct breakout 4,374 points (also said 4,373), 1,381 trades; retest more points than breakout (exact number not in transcript) with 54% accuracy and fewer trades; reversal 2,314 points, 56% accuracy, 180 trades.
6. Range filter on 60-min first candle: narrow (< 0.5% of price) vs wide (> 0.5%). Narrow: breakout 1,098, retest 2,956, reversal 1,763 points. Wide-range numbers and 5-min/15-min results are cut from the transcript.
B. Rules
- R1 60-min ORB direct breakout: enter on 60-min (or lower-TF) close beyond 9:15-10:15 high/low; SL opposite end; exit 15:15. Type intraday / Market Nifty / TF 60-min / Data intraday OHLC 2020-2026 / Testable yes / Claim 4,374 pts, 1,381 trades / Clarity high.
- R2 60-min ORB retest: after breakout, enter on pullback to the broken range edge; same SL/exit. Claim highest points, 54% accuracy / Testable yes / Clarity medium (retest definition not given).
- R3 60-min ORB reversal: after breakout fails and returns, enter opposite direction. Claim 2,314 pts, 56%, 180 trades / Testable yes / Clarity medium.
- R4 Narrow first-hour range (< 0.5%) + retest entry. Claim 2,956 pts (best of narrow-range set) / Testable yes / Clarity high.
C. Forecasts: none.
D. Comment: Good data-driven comparison; repeat on our data incl. 5/15-min and BankNifty, and add costs. Missing numbers mean the "winner" claimed in the title cannot be confirmed from transcript.

### Video 9: Result of 14-day VRR auction held 16 Dec 2026 | RBI press releases | rbi-prid-64203
Useful: NO — data only (notified Rs 2,00,000 cr, bids and allotment Rs 1,83,708 cr, cut-off 6.01%, weighted avg 6.02%); no trading rule.

### Video 10: Nifty weekly option strategy with ultra-wide breakeven – no adjustments | Option Seekho Academy | csjT683gLa0
Useful: YES
A. Key points
1. Enter on expiry day between 10:00 and 11:00 AM, for the next weekly expiry.
2. Legs: sell 1 lot ATM CE + 1 lot ATM PE (next weekly); buy 5 lots CE + 5 lots PE 600 points OTM in the following (next-to-next) weekly expiry; sell 2 lots CE + 2 lots PE 500 points OTM (next weekly); sell 4 lots CE + 4 lots PE 900 points OTM (next weekly).
3. Overall strict stop-loss 3% (base not stated — probably capital); no adjustments.
4. Example: 18 Nov, 10:16, Nifty ~26,000; ATM taken 25,900 (looks off by 100) (transcript may be wrong); expiry 25 Nov; buys in 2 Dec expiry 25,300 PE and 26,500 CE; sells 25,400 PE / 26,400 CE (2 lots), 25,000 PE / 26,800 CE (4 lots).
5. Breakeven range 24,984 to 26,868 (~2,000 points; about 1,000 each side).
6. Later the 4-lot far sells can be closed to make it safer (condition cut from transcript). Demo once says "sell 5 lots 600 OTM" but the rule says buy — buy is the consistent reading.
B. Rules
- R1 Ratio calendar structure as above, entered expiry day 10:00-11:00, SL 3%, no adjustments, exit at near-week expiry (exit of far longs not stated). Type options / Market Nifty / TF weekly / Data intraday option chain for two expiries / Testable yes / Claim ~2,000-point breakeven range / Clarity high.
C. Forecasts: none.
D. Comment: Net short 7 lots vs long 5 lots per side (different expiries) — the "no adjustment" safety depends on next-week longs keeping value; vega/gap risk on large moves must be tested. Unusual and worth a backtest.

### Video 11: Trading kaise sikhe – beginners | Spreading Gyan | dKh801lDOKY
Useful: NO — beginner basics (delivery vs intraday, market hours 9:15-3:30, buy call/put); no testable rule.

### Video 12: Option Chain for Beginners – Masterclass Part 1 | Tanisha Garg | hVJ311qSeAw
Useful: PARTLY
A. Key points
1. Option chain layout: calls left, strikes middle, puts right; LTP, IV, OI columns; Nifty strikes 50 apart.
2. Speaker says options expire every Tuesday (current weekly Nifty), example current expiry 15 Dec when date is 12 Dec.
3. Buy in-the-money strikes (strike on the side away from the target): for a call with Nifty ~25,900, choose strikes below spot; for puts, strikes above.
4. Example premiums: 25,750 CE ~285, 25,750 PE ~62.
B. Rules
- R1 For directional option buying, buy ITM (1-2 strikes) instead of ATM/OTM. Type options / Market Nifty / TF intraday / Entry same signal as any strategy / Data option premiums / Testable yes (compare ITM vs ATM vs OTM on identical signals) / Clarity medium.
C. Forecasts: none.
D. Comment: Basic tutorial; only the ITM-vs-OTM choice is worth a comparison test.

### Video 13: Stock Selection Strategies after market fall | Money Matters – Shubham Agrawal | l4sqRVRLqQg
Useful: YES
A. Key points
1. After a market fall build two watchlists: swing/momentum and long-term reversal.
2. Momentum list: stocks trading near 52-week high — within 20% (close ≥ 0.80 × 52-wk high), whole cash segment (not only Nifty 500), above 50 MA; good or average fundamentals both OK; need a big resistance zone and a swing setup.
3. Screener counts during demo: 62 (Nifty 500, within 25%), 139 (cash segment), 107 (within 20%), 396 (volume condition removed), 87 (plus above 50 MA).
4. Look for multiple-touch resistance (e.g., 4 rejections) such as 2019 pre-COVID highs; buy/review when zone is crossed. Examples: India Motor Parts, Gandhar Oil Refinery, Bajaj Auto, "Ujjivan … Finance" (transcript may be wrong).
5. Investment/reversal list: stocks up 15-35% from 52-week low AND above 50 and 200 EMA, market cap > Rs 500 cr.
6. Alternative: stocks within 10% below to 15% above 200 EMA, mcap > Rs 500 cr; then look for a setup.
B. Rules
- R1 Momentum: close ≥ 0.80 × 52-wk high and > 50 MA; buy breakout above a resistance with ≥ 3-4 prior rejections (multi-year). Type swing / Market NSE cash segment / TF daily-weekly / Stop number not given / Exit number not given / Data daily OHLC / Testable yes / Clarity medium.
- R2 Reversal: close 15-35% above 52-wk low and above 50 & 200 EMA, mcap > Rs 500 cr. Type positional / Testable yes / Clarity high (exit not given).
- R3 200 EMA band: close between 0.90× and 1.15× 200 EMA, mcap > Rs 500 cr → watch for setup. Testable partly / Clarity medium.
C. Forecasts: none.
D. Comment: Relative-strength-in-a-fall idea (near 52-wk high while market falls) is testable; multi-touch resistance needs a numeric definition (touch tolerance, count).

### Video 14: How to identify the next multibagger (IPO base breakout) | Art of Option Learning | t1O9OuiPMz0
Useful: YES
A. Key points
1. Setup: newly listed IPO makes a high within ~10 days to 2 months of listing, then trades below that high for 3-4 months (also 3, 6, 9, 12 months; longer base = stronger), then crosses it → buy.
2. Best variant: stock stays near IPO/listing price, does not go below listing-day open, consolidates ~6 months under the early high.
3. Skip IPOs that rise continuously for 4-8 months after listing.
4. Logic: anchor/investor lock-ins end at 3 months, 6 months, 1 year; their selling gets absorbed during the base.
5. Use weekly chart; SL = recent swing low; trail with each new swing low.
6. Fundamentals should be good (sales growth, margins).
7. Take at least 3 stocks per setup (one winner covers two stop-losses).
8. Examples (claims): high ~190 → 282; base ~1.5-2 yrs at ~160 → 375; 600 → 1,200-1,300 in 6-7 months; base 2-3 months, 280 → 483; breakout of 1,100 → +50% in 2-3 months; breakout 170-175 → 274.
B. Rules
- R1 IPO base breakout: listed ≤ 24 months; early high within first 2 months; ≥ 3 months (test 3/6/9/12) of closes below it, ideally not below listing-day open; buy weekly close above that high; SL last weekly swing low; trail swing lows. Type positional / Market NSE/BSE IPOs / TF weekly / Data IPO list, listing date/price, daily OHLC / Testable yes / Claim 2x-4x winners / Clarity high.
C. Forecasts: none.
D. Comment: Clear, codable and India-specific (lock-in expiry). Survivorship risk: test on all IPOs including failures.

### Video 15: High risk-reward strategy – small SL, big target (VWAP) | Bazaar Ke Mahir | xFdPTbBx0r0
Useful: YES
A. Key points
1. 5-min chart only; plain VWAP.
2. Condition 1: price has traded ≥ 30 minutes (half hour) continuously on one side of VWAP.
3. Condition 2: then two consecutive 5-min candles close on the other side of VWAP (one close is not enough).
4. Entry: when price comes back to VWAP after the two-candle break (retest) — trade in the new direction.
5. SL: beyond the high (for shorts) of the first breaking candle + 2-4 points; elsewhere he says the high of "the candle before the last" — ambiguous (transcript may be wrong).
6. Target: minimum 1:2. Examples: SL 20 pts → target 40 (move went 78); risk 6 pts → 36 pts.
7. Accuracy 50% with 1:2 is still profitable (generic).
B. Rules
- R1 Short: after ≥ 30 min above VWAP, two consecutive 5-min closes below VWAP; sell when price returns to VWAP; SL above first breaking candle high + 2-4 pts; target ≥ 2R. Type intraday / Market Nifty, BankNifty / TF 5-min / Data 5-min OHLCV / Testable yes / Clarity high.
- R2 Long mirror: after ≥ 30 min below VWAP, two 5-min closes above VWAP; buy at VWAP retest; SL below first breaking candle low - 2-4 pts; target ≥ 2R. Testable yes / Clarity high.
C. Forecasts: none.
D. Comment: Fully specified VWAP regime-flip + retest; good robot candidate. Entry needs a retest window limit (not given) — test e.g. same day / within 6 candles.

---

## Top 10 most promising rules
1. V1 R4 Nifty BTST close→next open with close > 21 EMA and > prev close (claim PF 2.16, DD 11%) — testable on daily data for all indices and F&O stocks.
2. V1 R1 Unfiltered Nifty close→open (claim 949%, 3,097 trades) — basic overnight-edge check across Sensex, BankNifty, stocks.
3. V14 R1 IPO base breakout (early high, ≥3-month base, lock-in expiry) — India-specific, clear rules.
4. V8 R4 60-min ORB with narrow (<0.5%) first-hour range and retest entry — data-backed (2,956 pts).
5. V15 R1/R2 VWAP 30-min side + two-close flip + VWAP retest, 2R — fully specified.
6. V2 R1/R2 Bald-top/bald-bottom first 15-min candle ORB — novel day filter.
7. V10 R1 Expiry-day ratio calendar (1 ATM short, 5 long 600 OTM next week, 2 short 500, 4 short 900), SL 3% — unusual structure, test tail risk.
8. V13 R1 Momentum watchlist: within 20% of 52-wk high and >50 MA, breakout of multi-touch resistance.
9. V13 R2 Reversal list: 15-35% above 52-wk low, above 50 & 200 EMA, mcap > Rs 500 cr.
10. V4 R1 Fundamental screen: 5-yr sales ≥15%, profit ≥12%, ROCE >15%, promoter ≥40%, no pledge.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","Nifty BTST no filter: buy at close, sell next open",futures,Nifty futures,daily (close to next open),"Buy 15:29 (or 15:15 candle close)",none,"Next day 9:15 open","Cost 0.06% round trip, leverage 1:4","Daily open/close or 15-min",yes,"949% return, 19% DD, 3097 trades, PF 1.5 (also quoted 730%, 18% DD)",high
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","BTST only if today close > previous close",futures,Nifty futures,daily,"Buy at close if close > prev close",none,"Next day open",n/a,"Daily OHLC",yes,"Profitable (numbers not given)",high
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","BTST only if today close > previous day high",futures,Nifty futures,daily,"Buy at close if close > prev day high",none,"Next day open",n/a,"Daily OHLC",yes,"422% return, DD 13%, PF ~1.5",high
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","BTST only if close > 21 EMA and close > previous close",futures,Nifty futures,daily,"Buy at close if both true",none,"Next day open","Speaker said 21 DMA then 21 EMA","Daily OHLC, 21 EMA",yes,"PF 2.16, DD 11%",high
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","BTST only if close > previous day high and > 21 EMA",futures,Nifty futures,daily,"Buy at close if both true",none,"Next day open",n/a,"Daily OHLC, 21 EMA",yes,"378% return, PF 2.1",high
Packet_2026-12-18_02,BbPYLkkWTzs,"3:15 PM BTST Strategy - PhonePe Invest","Apply BTST variants to F&O stock futures including downtrending stocks",futures,NSE F&O stocks,daily,"Buy at close (with or without filters)",none,"Next day open","Use futures not delivery (STT)","Daily OHLC of F&O stocks",yes,"Yes Bank 1700% return, 58% winners; PF 2.7 with a filter",medium
Packet_2026-12-18_02,CIjoIQwEbXE,"Best Intraday Strategy - Tanisha Garg","Bald-top first 15-min candle: long-only ORB on 5-min close above its high",intraday,Nifty,15-min + 5-min,"Close of first 5-min candle above 15-min high","Breakout candle low minus 1-2 points","At least 3R","First 15-min candle green with high - close <= 2 points; re-entry allowed after SL","5-min OHLC",yes,n/a,high
Packet_2026-12-18_02,CIjoIQwEbXE,"Best Intraday Strategy - Tanisha Garg","Bald-bottom first 15-min candle: short-only ORB on 5-min close below its low",intraday,Nifty,15-min + 5-min,"Close of first 5-min candle below 15-min low","Breakout candle high plus 1-2 points","At least 3R","First 15-min candle red with close - low <= 2 points; re-entry allowed","5-min OHLC",yes,n/a,high
Packet_2026-12-18_02,CIjoIQwEbXE,"Best Intraday Strategy - Tanisha Garg","Standard ORB on first 15/30/60-min candle",intraday,Nifty,"15, 30 or 60-min","Candle close beyond range","Breakout candle extreme or opposite range end",number not given,n/a,"Intraday OHLC",yes,n/a,high
Packet_2026-12-18_02,Ekdc3QsUZVU,"9/20 EMA Strategy Secret - Price Lesson","Long pullback to 9/20 EMA in uptrend with next-candle confirmation",swing,"Nifty, stocks",not given,"Next candle breaks high of bullish candle at 9/20 EMA","Signal candle low","50% at 2R or recent swing, trail rest until close below 9/20 EMA","Price above 9 and 20 EMA with HH/HL","OHLC, 9 and 20 EMA",yes,n/a,medium
Packet_2026-12-18_02,Ekdc3QsUZVU,"9/20 EMA Strategy Secret - Price Lesson","Short pullback to 9/20 EMA in downtrend with next-candle confirmation",swing,"Nifty, stocks",not given,"Next candle breaks low of bearish candle at 9/20 EMA","Signal candle high","50% at recent support, trail rest while below 9/20 EMA","Price below EMAs with LH/LL","OHLC, 9 and 20 EMA",yes,n/a,medium
Packet_2026-12-18_02,Ekdc3QsUZVU,"9/20 EMA Strategy Secret - Price Lesson","Skip signal if next candle does not break signal candle extreme; no counter-trend trades",other,Any,any,n/a,n/a,n/a,"Confirmation filter","OHLC",yes,n/a,high
Packet_2026-12-18_02,KkqxjtRCWXA,"Multibagger stocks till 2035 - Umesh Tripathi","Fundamental screen: 5y sales >=15%, 5y profit >=12%, 5y ROCE >15%, promoter >=40%, no pledge",investing,NSE/BSE all,annual,"Passes screen and price dips (dip size not given)",number not given,number not given,"Promoter change 3y < 3-4% (unclear), small mcap preferred","Point-in-time fundamentals, shareholding",yes,"Example stock ~1445% return",medium
Packet_2026-12-18_02,KkqxjtRCWXA,"Multibagger stocks till 2035 - Umesh Tripathi","Buy dips in stocks with long-term higher-high higher-low charts",investing,NSE stocks,monthly,"During declines when valuation good",number not given,number not given,n/a,"Monthly OHLC, valuation",partly,n/a,low
Packet_2026-12-18_02,LUXdr4ow38A,"VWAP Trading Strategy - Learn To Trade","Skip VWAP-pullback longs after an intraday climax volume bar",intraday,"Nifty, stocks",5-min (not stated),"Wait for new trend/breakout instead",n/a,n/a,"Climax = extreme volume big candle (threshold not given)","Intraday OHLCV, VWAP",yes,"VWAP pullback after climax works only 2-3 of 10 times",medium
Packet_2026-12-18_02,LUXdr4ow38A,"VWAP Trading Strategy - Learn To Trade","Short after multiple failed highs near VWAP and break of climax candle low",intraday,"Nifty, stocks",5-min (not stated),"Break below climax candle low",number not given,number not given,"Repeated failure to close above high","Intraday OHLCV, VWAP",partly,n/a,low
Packet_2026-12-18_02,LUXdr4ow38A,"VWAP Trading Strategy - Learn To Trade","Trend filter: longs only above VWAP with HH/HL, shorts only below with LH/LL",intraday,"Nifty, stocks",intraday,"Clear breakout/breakdown",n/a,n/a,n/a,"Intraday OHLCV, VWAP",yes,n/a,medium
Packet_2026-12-18_02,NUdScOXzWsg,"How High Are Private Equity Returns - Patrick Boyle","Benchmark PE/AIF/PMS against levered small-cap value index; avoid if excess return < fees",investing,"AIF, PMS, PE-backed products",annual,n/a,n/a,n/a,"PE ~80% US vs ACWI ~50%","Fund returns, small/value index returns",partly,"Buyout funds underperform right benchmark by 3.1%/yr; ~1%/yr outperformance last 20 yrs; IRR <10% by Mar 2024 vs S&P 30%",medium
Packet_2026-12-18_02,ONDfRmHRbeU,"Rakesh Jhunjhunwala with Mihir Bhatt","Contrarian pre-Budget long when market oversold in last 5-6 sessions before Budget",swing,"Nifty, Sensex",daily,"Close 1 day before Budget if 5-6 day return negative / oversold",number not given,"Number not given (test 1, 5, 20 days)","Extreme fear and bearish atmosphere","Budget dates, Sensex daily",yes,n/a,low
Packet_2026-12-18_02,YdQOakZD9IA,"Wrong ORB timeframe - 6-year backtest - PhonePe Invest","60-min ORB direct breakout",intraday,Nifty,60-min,"Close beyond 9:15-10:15 high/low","Opposite end of range","15:15",n/a,"Intraday OHLC Jul 2020-2026",yes,"4374 raw points, 1381 trades, no costs",high
Packet_2026-12-18_02,YdQOakZD9IA,"Wrong ORB timeframe - 6-year backtest - PhonePe Invest","60-min ORB retest entry after breakout",intraday,Nifty,60-min,"Pullback to broken range edge after breakout","Opposite end of range","15:15","Retest definition not given","Intraday OHLC",yes,"More points than breakout, 54% accuracy, fewer trades",medium
Packet_2026-12-18_02,YdQOakZD9IA,"Wrong ORB timeframe - 6-year backtest - PhonePe Invest","60-min ORB reversal after failed breakout",intraday,Nifty,60-min,"Opposite direction after breakout fails",number not given,"15:15",n/a,"Intraday OHLC",yes,"2314 points, 56% accuracy, 180 trades",medium
Packet_2026-12-18_02,YdQOakZD9IA,"Wrong ORB timeframe - 6-year backtest - PhonePe Invest","Narrow first-hour range (<0.5%) with retest entry",intraday,Nifty,60-min,"Retest entry when first-hour range < 0.5%","Opposite end of range","15:15","Narrow: breakout 1098, retest 2956, reversal 1763 pts","Intraday OHLC",yes,"2956 points for retest",high
Packet_2026-12-18_02,csjT683gLa0,"Nifty weekly ultra-wide breakeven - Option Seekho","Expiry-day ratio calendar: sell 1 ATM CE+PE, buy 5 CE+PE 600 OTM next-next week, sell 2 at 500 OTM, sell 4 at 900 OTM",options,Nifty,weekly,"Expiry day 10:00-11:00 for next weekly expiry","3% overall (base not stated)","Near-week expiry; far 4-lot sells may be closed early","No adjustments; example 18 Nov Nifty ~26000","Intraday option chain for two expiries",yes,"Breakeven 24984-26868 (~2000 points)",high
Packet_2026-12-18_02,hVJ311qSeAw,"Option Chain for Beginners - Tanisha Garg","Buy ITM strikes (away from target) instead of ATM/OTM for directional trades",options,Nifty,intraday,"Same signal, ITM strike",n/a,n/a,"Strikes 50 apart","Option premiums by strike",yes,n/a,medium
Packet_2026-12-18_02,l4sqRVRLqQg,"Stock Selection Strategies - Shubham Agrawal","Momentum list: close >= 0.80 x 52-wk high and > 50 MA; buy breakout of multi-touch resistance",swing,NSE cash segment,daily-weekly,"Breakout above resistance with 3-4+ rejections",number not given,number not given,"Whole cash segment; resistance can be multi-year (e.g. 2019 highs)","Daily OHLC, 52-wk high",yes,n/a,medium
Packet_2026-12-18_02,l4sqRVRLqQg,"Stock Selection Strategies - Shubham Agrawal","Reversal list: 15-35% above 52-wk low and above 50 & 200 EMA, mcap > Rs 500 cr",positional,NSE stocks,daily,"Passes filter",number not given,number not given,n/a,"Daily OHLC, market cap",yes,n/a,high
Packet_2026-12-18_02,l4sqRVRLqQg,"Stock Selection Strategies - Shubham Agrawal","200 EMA band: close between 0.90x and 1.15x of 200 EMA, mcap > Rs 500 cr, then wait for setup",positional,NSE stocks,daily,"Setup inside band (not defined)",number not given,number not given,n/a,"Daily OHLC, 200 EMA",partly,n/a,medium
Packet_2026-12-18_02,t1O9OuiPMz0,"Next multibagger - IPO base breakout - Art of Option Learning","IPO base breakout: early high within 2 months of listing, >=3 months below it, buy weekly close above",positional,NSE/BSE IPOs,weekly,"Weekly close above early post-listing high","Last weekly swing low","Trail successive swing lows","Ideally holds above listing-day open; skip IPOs rising 4-8 months nonstop; take >=3 stocks","IPO list, listing price, daily/weekly OHLC",yes,"Winners 2x-4x (e.g. 600 to 1200-1300, 280 to 483)",high
Packet_2026-12-18_02,xFdPTbBx0r0,"High risk-reward VWAP strategy - Bazaar Ke Mahir","Short: >=30 min above VWAP, then two 5-min closes below, sell at VWAP retest",intraday,"Nifty, BankNifty",5-min,"Price returns to VWAP after two closes below","First breaking candle high + 2-4 pts (ambiguous)","At least 2R","Retest window not given","5-min OHLCV, VWAP",yes,"e.g. SL 20 pts target 40 (went 78)",high
Packet_2026-12-18_02,xFdPTbBx0r0,"High risk-reward VWAP strategy - Bazaar Ke Mahir","Long: >=30 min below VWAP, then two 5-min closes above, buy at VWAP retest",intraday,"Nifty, BankNifty",5-min,"Price returns to VWAP after two closes above","First breaking candle low - 2-4 pts","At least 2R","Retest window not given","5-min OHLCV, VWAP",yes,"e.g. risk 6 pts reward 36",high
```

ALL VIDEOS DONE: 15
