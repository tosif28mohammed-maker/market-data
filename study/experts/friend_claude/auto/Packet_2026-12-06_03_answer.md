# Packet_2026-12-06_03 - Answer

Note: rule numbers that appear only in Gemini notes (not traceable to the speaker) are marked 'Gemini only - unverified'.

### Video 1: Positive, Negative or Neutral? Key Triggers for Indian Market Today | Anil Singhvi | Zee Business | 1dluTPn8HRA
Useful: PARTLY

**A. Key points**
1. Pre-open checklist: positives = upper-level recovery, FII net cash buying, India VIX cooling; neutral = small DII buying (2nd day), light PCR, mixed mid/smallcaps, rupee fall paused; negatives = strong DXY, Nifty stalling at 25,900-26,000, heavy 26,000 CE OI.
2. 26,000 CE OI (weekly + monthly) stated as ~2 crore shares (transcript/Gemini may be wrong - unit could be contracts or lakh shares).
3. Event override: a 10:00 AM RBI Governor policy announcement makes all pre-open/derivative triggers secondary for the day.
4. Crude fell 2.5% to below $93 on fundamentals: global inventories built 4 weeks in a row, US crude stocks +33M barrels (very large for one week - transcript may be wrong), record US output, Russian exports unhindered, Gulf shipping back to pre-war levels.
5. Principle: geopolitics-driven crude moves are temporary; supply/inventory-driven trends are durable.

**B. Rules**
- **R1. No fresh directional Nifty/BankNifty intraday trade between 9:15 and 10:00 on days with a scheduled 10:00 AM RBI policy announcement; ignore pre-open VIX/PCR/FII signals that day**
  - Type: intraday | Market: Nifty, BankNifty | Timeframe: intraday (1-5 min)
  - Entry: Only after the 10:00 announcement, in direction of post-event move (trigger number not given) | Stop: number not given | Exit: Intraday close (Gemini's 15:15 is not from the video)
  - Conditions: RBI policy day with 10:00 announcement | Data needed: RBI policy calendar; 1-min index data
  - Testable: yes | Claim: Pre-open triggers lose predictive value on policy days | Clarity: high
- **R2. When Nifty trades 25,900-26,000 and combined weekly+monthly 26,000 CE OI is very large (~2 crore shares as stated), treat 26,000 as a cap: no fresh longs, range/short bias**
  - Type: options | Market: Nifty | Timeframe: intraday to swing
  - Entry: Short/sell-call or range strategy near 25,900-26,000 | Stop: Daily close above 26,000 | Exit: Target number not given; invalidated by close above 26,000
  - Conditions: Repeated stalling at 25,900-26,000 + highest CE OI at 26,000 | Data needed: NSE option chain OI by strike (weekly+monthly)
  - Testable: yes | Claim: Highest call-OI strike acts as resistance | Clarity: medium
- **R3. Follow crude trends that are backed by inventory/production data (e.g. 4 straight weeks of global inventory build, record US output); fade crude spikes driven only by geopolitical news**
  - Type: macro | Market: Crude oil (Brent/WTI); India macro bias | Timeframe: weeks to months
  - Entry: Bias with trend confirmed by inventory build 4 weeks in a row (number not given for price trigger) | Stop: number not given | Exit: number not given
  - Conditions: Inventory build >=4 consecutive weeks; record production; normal shipping flows | Data needed: EIA weekly inventories, OPEC/IEA data, Brent daily
  - Testable: partly | Claim: Fundamental crude trends are durable, war spikes temporary | Clarity: medium

**C. Forecasts to track**
- Nifty 25,900-26,000 = resistance zone; daily close above 26,000 needed to negate (video date not given - likely around an RBI policy day).
- Crude below $93 with bearish fundamental bias (time frame not given).

**D. Comment:** New: explicit 'event override' rule (no trades before 10:00 RBI) and the inventory-vs-geopolitics crude filter. Weak: OI unit '2 crore shares' is unclear and the US +33M barrel weekly build is implausibly large; Gemini invented the 15:15 exit.

### Video 2: First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | 3MBQbec6ri4
Useful: YES

**A. Key points**
1. Macro ceiling: crude above $85/bbl and USDINR near all-time low (~96; Gemini wrongly wrote 'Rupee $96') = no sustainable broad rally.
2. Bank Nifty cannot break major resistance (example 58,300) until crude falls into $75-78.
3. Nifty futures closing at a discount to spot (example -28 to -30 pts) = short build-up / weak sentiment.
4. India VIX below its 200 DMA (~14.40) = low crash/panic risk.
5. ICICI Bank: reversed 4 times from 1430-1445 in 9 months, each time falling 5.5%-9% within 8-12 sessions; range 1345-1445 until decisive break of 1445.
6. Reliance: no fresh longs until daily close above 50 DMA (~1330); below 1290 selling increases.
7. Blue Star: inverse H&S breakout + cross of 100 DMA + break of 2-month swing high + rising volume and delivery = positional long; target 1890, stop 1677.
8. Logical: highest conviction when employees, customers and direct competitors (e.g. peer AMCs in an anchor book) all invest.
9. Logical: Indian IT tracks Accenture, not IBM; an IBM crash (stated 25%) should not trigger panic selling in Indian IT.

**B. Rules**
- **R1. If Brent > $85/bbl AND USDINR near life high (~96), do not build aggressive fresh index longs; book profit/hedge near resistance; resume when crude < $78 and INR stabilises**
  - Type: macro | Market: Nifty, broad Indian equity | Timeframe: positional
  - Entry: Pause fresh longs; hedge/book profit at resistance | Stop: number not given | Exit: Re-enable longs when crude < $78 and rupee stable
  - Conditions: Brent > 85; USDINR at/near record | Data needed: Brent daily, USDINR daily, Nifty daily
  - Testable: yes | Claim: Crude + rupee weakness cap rallies | Clarity: medium
- **R2. Do not trust a Bank Nifty breakout above major resistance (e.g. 58,300) while crude > $78; take fresh breakout buys only when crude < $75-78**
  - Type: positional | Market: BankNifty | Timeframe: swing
  - Entry: Crude < 75-78 and BankNifty breaks resistance -> buy; crude > 78 near resistance -> fade | Stop: 300 pts above resistance for fades (Gemini only - unverified) | Exit: Swing support 56,550-56,850 (Gemini only - unverified)
  - Conditions: Crude level filter | Data needed: Brent daily, BankNifty daily
  - Testable: yes | Claim: Crude must fall to 75-78 for BankNifty breakout | Clarity: medium
- **R3. Nifty futures closing at >=25-30 pt discount to spot = short build-up; next day sell pullbacks until premium returns**
  - Type: futures | Market: Nifty futures | Timeframe: 1 day
  - Entry: Short on pullback into resistance (15 Jul 2026 levels: 24,125-24,250) | Stop: 24,325 | Exit: Target 23,965-24,000
  - Conditions: Previous close: futures discount 25-30+ pts (example -28 to -30) | Data needed: Daily futures and spot close; days to expiry; dividend calendar
  - Testable: yes | Claim: Futures discount signals bearish positioning | Clarity: medium
- **R4. While India VIX closes below its 200 DMA (~14.40), expect no structural crash; buy dips at support**
  - Type: swing | Market: Nifty | Timeframe: swing
  - Entry: Buy at support (e.g. Nifty 50 DMA / swing low) | Stop: 50-70 pts below support (Gemini only - unverified) | Exit: Resistance / swing high
  - Conditions: VIX daily close < VIX 200 DMA | Data needed: India VIX daily, Nifty daily
  - Testable: yes | Claim: Crash risk low while VIX < 200 DMA | Clarity: medium
- **R5. ICICI Bank: sell/book profit in 1430-1445 band; accept breakout only on sustained close above 1445**
  - Type: swing | Market: ICICI Bank (cash/futures) | Timeframe: 8-12 sessions
  - Entry: Sell at 1430-1445 | Stop: Daily close above 1445 (Gemini says 1455) | Exit: Target 1345 (5.5%-9% fall)
  - Conditions: Price in 1430-1445 band | Data needed: ICICI daily OHLC
  - Testable: yes | Claim: 4 reversals in 9 months from 1430-1445, each 5.5%-9% down within 8-12 sessions | Clarity: high
- **R6. Reliance: no fresh long while below 50 DMA (~1330); buy only after daily close above 50 DMA; below 1290 expect more selling**
  - Type: swing | Market: Reliance | Timeframe: swing
  - Entry: Daily close > 50 DMA | Stop: number not given (Gemini's 2% below 50 DMA is unverified) | Exit: Swing high or stop
  - Conditions: 50 DMA gate; 1290 breakdown level | Data needed: Reliance daily OHLC, 50 DMA
  - Testable: yes | Claim: Below 50 DMA = sideways to negative | Clarity: high
- **R7. Scanner version of Blue Star setup: inverse H&S breakout + close above 100 DMA + break of 2-month swing high + volume and delivery % above recent average -> positional long**
  - Type: positional | Market: Indian cash stocks | Timeframe: daily, weeks
  - Entry: Close after breakout satisfying all conditions | Stop: 1677 for Blue Star (general: number not given) | Exit: 1890 for Blue Star (general: number not given)
  - Conditions: All four filters on same candle | Data needed: Daily OHLCV, delivery %, 100 DMA
  - Testable: partly (H&S needs pattern definition) | Claim: none | Clarity: medium
- **R8. Three-stakeholder test: highest conviction when employees, customers and direct competitors (e.g. peer AMCs in anchor book) all own the stock**
  - Type: investing | Market: IPOs / Indian stocks | Timeframe: years
  - Entry: Check anchor list + ESOP/customer holdings | Stop: number not given | Exit: number not given (Gemini's 3-5 yrs is unverified)
  - Conditions: All three groups invested | Data needed: IPO anchor allocation lists, shareholding
  - Testable: partly | Claim: none | Clarity: medium
- **R9. Indian IT gap-down caused only by a non-Accenture US tech crash (e.g. IBM -25% as stated) = contrarian buy; track Accenture results instead**
  - Type: swing | Market: Indian IT stocks | Timeframe: days to weeks
  - Entry: Buy panic gap-down | Stop: number not given | Exit: Mean reversion (number not given)
  - Conditions: Trigger is IBM/hardware-legacy news, not Accenture | Data needed: US tech earnings dates, Nifty IT daily
  - Testable: partly | Claim: Indian IT mirrors Accenture | Clarity: medium

**C. Forecasts to track**
- 15 Jul 2026: Nifty resistance 24,125-24,250, target 23,965-24,000, stop 24,325.
- 15 Jul 2026: Bank Nifty no sustained break of 58,300 unless crude falls to $75-78.
- 15 Jul 2026: ICICI Bank range 1345-1445.
- 15 Jul 2026: Reliance needs close above 50 DMA (~1330); below 1290 weak.
- 15 Jul 2026: Blue Star target 1890, stop 1677.

**D. Comment:** New: specific crude thresholds ($85 ceiling, $75-78 BankNifty gate), the VIX-200 DMA regime filter and the ICICI cyclical claim, which can be checked. Weak: $75 and $78 are both used as the trigger; a futures discount can also come from dividends or expiry, not only bearishness; several stops are Gemini add-ons.

### Video 3: First Trade 18th November 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | 3mjjj68McJk
Useful: PARTLY

**A. Key points**
1. After a one-way rally, the first big Nifty gap-down (150-200 pts) tends to get a bounce; buy the dip, do not short aggressively.
2. Multi-session copper fall -> negative for wire/cable makers (Polycab, KEI): sell on rise.
3. Gold breaking key support -> avoid gold-loan NBFCs (Muthoot, Manappuram) until gold reverses.
4. PE/foreign promoter clean-up block deal of the remaining stake removes the supply overhang -> multi-year re-rating.

**B. Rules**
- **R1. After a multi-week one-way Nifty rally, the first 150-200 pt gap-down open: buy the first dip at support, avoid shorting**
  - Type: intraday | Market: Nifty | Timeframe: intraday
  - Entry: First confirmation candle at support (18 Nov 2026: 25,150-25,250) | Stop: Day low / 50-70 pts (Gemini only - unverified) | Exit: Previous close or 70-100 pt bounce (Gemini only - unverified)
  - Conditions: Rally length number not given; gap 150-200 pts; first gap-down after rally | Data needed: Nifty 1-min/daily, gap history
  - Testable: yes | Claim: First gap-down after a rally gets bought | Clarity: medium
- **R2. When copper makes a sharp multi-session fall / multi-month low, avoid longs in cable stocks (Polycab, KEI) and sell bounces**
  - Type: swing | Market: Polycab, KEI | Timeframe: swing
  - Entry: Short at resistance/intraday bounce after copper breakdown | Stop: Above recent swing high | Exit: Support (number not given)
  - Conditions: Copper multi-session decline | Data needed: LME/MCX copper daily, stock daily
  - Testable: yes | Claim: Falling copper hurts cable margins (inventory loss) | Clarity: medium
- **R3. While spot gold is in a downtrend after breaking major support, avoid longs in gold-loan NBFCs (Muthoot, Manappuram)**
  - Type: swing | Market: Muthoot Finance, Manappuram | Timeframe: swing
  - Entry: No longs / short bias after gold breakdown | Stop: Stock swing high | Exit: When gold reclaims key MA/resistance (number not given)
  - Conditions: Gold below key support | Data needed: Gold daily, NBFC daily
  - Testable: yes | Claim: Lower collateral value slows gold-loan growth | Clarity: medium
- **R4. When PE/foreign promoter sells its whole remaining stake in a clean-up block deal and institutions absorb it, accumulate near the block floor price**
  - Type: investing | Market: Indian stocks | Timeframe: 2-3 years (Gemini)
  - Entry: Near block-deal floor price / consolidation base | Stop: 8-10% below floor on weekly close (Gemini only - unverified) | Exit: 2x re-rating (Gemini only - unverified)
  - Conditions: Remaining stake fully exited (10-15% per Gemini) | Data needed: NSE/BSE block deal data, shareholding
  - Testable: partly | Claim: Overhang removal triggers re-rating | Clarity: medium

**C. Forecasts to track**
- 18 Nov 2026: Nifty support band 25,150-25,250 after first gap-down; bounce expected.
- From 18 Nov 2026: cable stocks weak while copper falls; gold-loan NBFCs weak while gold is in a downtrend.

**D. Comment:** New: 'first gap-down after a rally = buy' is a clean, testable event rule. Weak: cable makers mostly pass copper costs through, so the effect of falling copper is ambiguous; most stop/target numbers are Gemini's, not the speaker's.

### Video 4: Anchored VWAP Explained Using Historical Nifty Charts | Bharat Jhunjhunwala | 6aBAlzUkVHc
Useful: YES

**A. Key points**
1. AVWAP = VWAP calculated from a chosen anchor bar; acts as 'fair value' where institutions execute.
2. Three anchors: (1) swing high/low, (2) first weekly candle (Monday open), (3) high-volume event candle (earnings/news).
3. Uptrend: buy dips to AVWAP; downtrend: short rallies to AVWAP.
4. Stop just beyond the AVWAP line (buffer number not given).
5. Do not chase when price is far above AVWAP; wait for return to fair value.
6. One chart example showed ~6:1 reward:risk (CLAIM).

**B. Rules**
- **R1. Swing-anchored AVWAP retest: in an uptrend anchor at the latest swing low and buy the pullback to it; in a downtrend anchor at the swing high and short the rally to it**
  - Type: swing | Market: Nifty, stocks | Timeframe: any (daily/hourly)
  - Entry: Touch of AVWAP from the trend side | Stop: Just beyond AVWAP (buffer number not given) | Exit: Target number not given (example ~6:1 R:R)
  - Conditions: Trend defined (number not given - suggest price above/below 50 DMA) | Data needed: OHLCV with volume
  - Testable: yes | Claim: ~6:1 R:R in example | Clarity: high
- **R2. Weekly-open AVWAP: anchor AVWAP at Monday's open; if price is above it trade long on every 15m/30m/1h pullback to it, if below short every retest**
  - Type: intraday | Market: Nifty, BankNifty, stocks | Timeframe: 15m-1h, intra-week
  - Entry: Pullback/retest of weekly AVWAP | Stop: Opposite side of AVWAP | Exit: Target number not given (intraday or end of week)
  - Conditions: Side of weekly AVWAP decides direction | Data needed: Intraday OHLCV
  - Testable: yes | Claim: none | Clarity: high
- **R3. Event AVWAP: anchor at a candle with exceptional volume (earnings/news); trade the first retest of that AVWAP in the event's direction**
  - Type: swing | Market: Stocks, indices | Timeframe: daily/intraday
  - Entry: Retest of event AVWAP | Stop: Just beyond AVWAP | Exit: Target number not given
  - Conditions: Volume spike threshold number not given (suggest >=2x 20-day avg - tester's choice) | Data needed: OHLCV, earnings dates
  - Testable: yes | Claim: none | Clarity: medium
- **R4. Do not enter when price is extended far from the relevant AVWAP; wait for return to AVWAP**
  - Type: other | Market: All | Timeframe: any
  - Entry: Only at AVWAP | Stop: n/a | Exit: n/a
  - Conditions: Extension threshold number not given | Data needed: OHLCV
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** Not new (Brian Shannon-style AVWAP) but well structured and fully codeable. Weak: no buffer for 'just below', no trend definition, no target; the 6:1 is a single chosen chart.

### Video 5: Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks | Trading Edge by PhonePe Invest | 700AfCmKQ0M
Useful: YES

**A. Key points**
1. Monthly-timeframe momentum system aiming at multi-year 2x-4x holds (CLAIM).
2. Run scan after the last trading day of the month.
3. Indicators: monthly RSI (default length, bands 60/40) and 20 EMA.
4. Select only stocks with monthly RSI between 60 and 65 inclusive; reject >65 and <60.
5. Entry: buy-stop above signal month's high during the next month.
6. Exit: monthly close below 20 EMA AND next month breaks that candle's low; close below 20 EMA alone is not an exit.
7. Market filter: no new entries while Nifty monthly RSI < 40; existing positions held per exit rule.
8. Max 5 new stocks per month; risk 0.25%/0.5%/1%/1.5% of capital; initial risk = entry - 20 EMA.
9. Same exit rule used to clean out old losers (e.g. Yes Bank).

**B. Rules**
- **R1. At month-end, select stocks with monthly RSI(14) between 60 and 65; buy next month on a break of the signal month's high**
  - Type: positional | Market: Indian stocks | Timeframe: monthly
  - Entry: Buy-stop at signal-month high | Stop: Monthly 20 EMA (initial risk) | Exit: See 20 EMA two-step exit
  - Conditions: RSI 60-65 at monthly close | Data needed: Monthly OHLC, RSI(14), 20 EMA
  - Testable: yes | Claim: 2x-4x multi-year returns | Clarity: high
- **R2. Two-step exit: exit only when a month closes below the 20 EMA AND the following month trades below that month's low**
  - Type: positional | Market: Indian stocks | Timeframe: monthly
  - Entry: n/a | Stop: n/a | Exit: Break of low of the first monthly close below 20 EMA
  - Conditions: Both conditions required | Data needed: Monthly OHLC, 20 EMA
  - Testable: yes | Claim: Reduces whipsaw exits | Clarity: high
- **R3. Regime filter: no new long entries while Nifty monthly RSI < 40; keep existing holdings under the normal exit**
  - Type: positional | Market: Nifty filter for stocks | Timeframe: monthly
  - Entry: Entries off while Nifty monthly RSI < 40 | Stop: n/a | Exit: Existing positions per 20 EMA rule
  - Conditions: Nifty monthly RSI | Data needed: Nifty monthly OHLC
  - Testable: yes | Claim: none | Clarity: high
- **R4. Max 5 new stocks per month; quantity = capital x risk% (0.25/0.5/1/1.5%) / (entry - 20 EMA)**
  - Type: positional | Market: Indian stocks | Timeframe: monthly
  - Entry: Top 5 candidates (ranking number not given) | Stop: Entry - 20 EMA distance | Exit: System exit
  - Conditions: Max 5 new per month | Data needed: Capital, prices, 20 EMA
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment:** New: the narrow 60-65 RSI band (rejects >65) and the two-step EMA exit; fully backtestable on monthly data. Weak: no rule for ranking more than 5 candidates; a gap through the monthly high adds slippage; small sample of monthly signals and survivorship bias risk.

### Video 6: First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | 8WaINwkwnRo
Useful: PARTLY

**A. Key points**
1. Explains SEBI's new cash-market closing timings (closing session / auction) - verify all times against the final NSE circular.
2. Reference price computed at 3:31 PM.
3. 3:31-3:36 PM: market + limit orders; 3:36-3:38 PM: limit only; 3:38-3:40 PM: random close (order entry ends at a random moment).
4. Expiry day: index derivatives stop at 3:30 PM, stock derivatives at 3:45 PM (as per notes).
5. Post-closing session 3:50-4:00 PM, limit orders allowed.
6. Extra 15 minutes (3:30-3:45) seen as useful volume for intraday traders.

**B. Rules**
- **R1. Cash market reference price is set at 3:31 PM; use it as the benchmark for closing-session orders**
  - Type: other | Market: NSE cash | Timeframe: daily close
  - Entry: Closing-session orders vs 3:31 reference | Stop: n/a | Exit: n/a
  - Conditions: New closing-session regime | Data needed: NSE circular; tick data 3:15-4:00
  - Testable: no (market-structure fact - verify) | Claim: none | Clarity: medium
- **R2. Closing session: market+limit orders 3:31-3:36, limit only 3:36-3:38, random end between 3:38-3:40**
  - Type: other | Market: NSE cash | Timeframe: daily close
  - Entry: Place orders in the right window | Stop: n/a | Exit: n/a
  - Conditions: New closing-session regime | Data needed: NSE circular
  - Testable: no (fact - verify) | Claim: none | Clarity: medium
- **R3. Expiry days: index derivatives stop at 3:30 PM, stock derivatives at 3:45 PM - square off before the cut-off**
  - Type: options | Market: NSE F&O | Timeframe: expiry day
  - Entry: n/a | Stop: n/a | Exit: Mandatory exit before cut-off
  - Conditions: Expiry day | Data needed: NSE circular
  - Testable: no (fact - verify) | Claim: none | Clarity: medium
- **R4. Post-closing session 3:50-4:00 PM accepts limit orders at the closing price**
  - Type: other | Market: NSE cash | Timeframe: post-close
  - Entry: Limit orders 3:50-4:00 | Stop: n/a | Exit: n/a
  - Conditions: n/a | Data needed: NSE circular
  - Testable: no (fact - verify) | Claim: none | Clarity: medium
- **R5. Use the extra 3:30-3:45 PM volume on expiry days for short-term trades (Gemini's '2x average volume' trigger is not from the video)**
  - Type: intraday | Market: NSE stocks/F&O | Timeframe: last 15 min
  - Entry: Volume trigger number not given | Stop: number not given | Exit: Before 3:45
  - Conditions: Expiry day | Data needed: 1-min volume 3:15-3:45
  - Testable: partly | Claim: Extra 15 min adds useful volume | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment:** Useful only as market-structure facts to wire into backtests (close times change the 'close' price). Weak: the 'random closure' wording and the 3:30 vs 3:45 split need checking against the final circular; Gemini's '10-day MA' stock rule is generic/invented and was dropped.

### Video 7: Day 17 || Nifty 50 Expiry Trading || Scalping series | Pratyay Prakash | 8ZW7_NrLjkE
Useful: PARTLY

**A. Key points**
1. Expiry-day Nifty scalping using an EMA, intraday high/low breaks and option premiums.
2. Waits for the intraday high to break before 9:30 AM, then looks for a reversal.
3. Red candle closing below the EMA = scalp short entry.
4. Touch of intraday low (or EMA) = full exit.
5. Cheap put premium used to add to position on expiry.
6. OI difference not used as primary filter when small.
7. Gemini numbers (20 EMA on 5-min, 10-15 pt stop, 200-300 pt target, >10% premium gap, Rs 1.15 lakh capital, 50%/20% capital rules) are probably not from the video; the 200-300 pt target is implausible for a scalp.

**B. Rules**
- **R1. Expiry day: if Nifty breaks its opening intraday high before 9:30, look for a failed-breakout reversal short (buy put)**
  - Type: options | Market: Nifty weekly options | Timeframe: 1-5 min, expiry day
  - Entry: After breakout fails (confirmation number not given) | Stop: Above breakout high (10-15 pts per Gemini - unverified) | Exit: Intraday low (Gemini's 200-300 pts looks wrong)
  - Conditions: Before 9:30; expiry day | Data needed: Nifty 1-min, option premiums
  - Testable: yes | Claim: none | Clarity: low
- **R2. Short scalp when a red candle closes below the EMA (Gemini: 20 EMA on 5-min) while price stays under it**
  - Type: intraday | Market: Nifty futures / puts | Timeframe: 5 min (per Gemini)
  - Entry: Close of red candle below EMA | Stop: Above the EMA / recent high (Gemini's '50 pts below entry' is the wrong side for a short) | Exit: Intraday low
  - Conditions: Price below EMA | Data needed: Nifty 5-min
  - Testable: yes | Claim: none | Clarity: low
- **R3. On expiry, add to the short when put premium is noticeably cheap vs calls (threshold number not given; Gemini's >10% is unverified)**
  - Type: options | Market: Nifty weekly options | Timeframe: expiry day
  - Entry: Add puts at market | Stop: Original stop | Exit: Same as original
  - Conditions: Cheap put premium | Data needed: Option chain tick data
  - Testable: partly | Claim: none | Clarity: low
- **R4. Exit the whole scalp when price reaches the intraday low (target) or crosses back over the EMA (stop)**
  - Type: intraday | Market: Nifty | Timeframe: 1-5 min
  - Entry: n/a | Stop: EMA cross back | Exit: Intraday low
  - Conditions: Open scalp | Data needed: Nifty 1-min
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** The core idea (failed early-high breakout on expiry, EMA trigger) is testable, but the Gemini summary is internally inconsistent (short stop below entry; exit at 'low or EMA' mixes target and stop). Treat all numbers as unverified; capital/P&L rules excluded.

### Video 8: How to Become MASTER in Market Trend Analysis? FII DII data analysis | FII DII activity | Updex | 8b9KRv_0jx8
Useful: PARTLY

**A. Key points**
1. Source: NSE participant-wise derivatives data ('NAK website' is almost certainly a transcript error for NSE), free, daily.
2. Download after market close (~6:30 PM IST; Gemini also wrote 6:30 AM - error).
3. Net = buy contracts - sell contracts per segment: index futures, index options, stock futures, stock options.
4. Net positive index fut + opt = bullish next day; negative = bearish.
5. Net stock-derivative positions in heavyweights (Reliance, HDFC) strengthen the bias.
6. Combine with cash-market net buy/sell.
7. Apply at 9:15-9:30 open. No price entry/stop/target given.
8. CLAIM: 82-90% accuracy.

**B. Rules**
- **R1. Each evening (~6:30 PM) download NSE participant-wise data and compute net = buy - sell contracts for index fut, index opt, stock fut, stock opt**
  - Type: other | Market: Nifty, BankNifty | Timeframe: daily
  - Entry: n/a | Stop: n/a | Exit: n/a
  - Conditions: n/a | Data needed: NSE participant-wise OI / volume files
  - Testable: yes | Claim: none | Clarity: high
- **R2. If FII net (index futures + index options) > 0, bullish bias next day: go long Nifty at 9:15-9:30; if < 0, short**
  - Type: futures | Market: Nifty, BankNifty futures | Timeframe: 1 day
  - Entry: Market open 9:15-9:30 in bias direction | Stop: number not given (Gemini's 0.5-1% is not from video) | Exit: Intraday close (number not given)
  - Conditions: Sign of net position | Data needed: NSE participant data, Nifty daily
  - Testable: yes | Claim: 82-90% accuracy | Clarity: medium
- **R3. Increase bias when stock-derivative net and heavyweight stocks (Reliance, HDFC) agree with the index signal**
  - Type: futures | Market: Nifty | Timeframe: 1 day
  - Entry: Add size when aligned | Stop: number not given | Exit: Same as base
  - Conditions: Stock F&O net same sign | Data needed: Participant data, stock-level OI
  - Testable: partly | Claim: Heavyweights move index more than index futures | Clarity: medium
- **R4. Combine cash-market net (FII/DII) with derivative net; trade only when combined sign is clear**
  - Type: futures | Market: Nifty | Timeframe: 1 day
  - Entry: Combined sign | Stop: number not given | Exit: Intraday
  - Conditions: Combined net sign | Data needed: NSE FII/DII cash data + participant data
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** Free, codeable data source; worth backtesting. Major weakness: netting index-option buy minus sell contracts without separating calls and puts is meaningless (buying puts is bearish); fix with (CE long + PE short) - (CE short + PE long). The 82-90% accuracy claim is unverified.

### Video 9: Are Indian Markets Cheap, Reasonable or Expensive? | Market Outlook | HDFC Mutual Fund | HDFC Mutual Fund | 8jcafRekxZA
Useful: PARTLY

**A. Key points**
1. Markets roughly flat for ~2 years, so valuations have reset.
2. Nifty (large caps) at PE 17-18x, ~10% below 10-yr average.
3. Midcap premium to large caps went from 50-60% (Sep 2024) to ~10% discount: ~40% valuation swing driven by ~20% annual earnings growth.
4. India GDP 7-8%, strong urban consumption, rising wages, credit growth ~19% (looks high - transcript may be wrong).
5. Rural demand may soften on El Nino monsoon deficit.
6. Public capex ~+18% YTD; corporate capex 8-10%.
7. US growth ~2.5%, AI capex, inflation ~3.5%; China weak, property at 20-yr lows, exports +22% in H1 2024 (date/number look wrong - transcript may be wrong).
8. View: positive on India, especially large caps.

**B. Rules**
- **R1. Overweight large caps when Nifty PE is >=10% below its 10-year average (example 17-18x)**
  - Type: investing | Market: Nifty / large-cap funds | Timeframe: years
  - Entry: Nifty PE <= 0.9 x 10-yr avg | Stop: number not given | Exit: Exit/underweight threshold number not given
  - Conditions: Valuation only | Data needed: Nifty PE history (NSE)
  - Testable: yes | Claim: Lower valuations + earnings growth = positive returns | Clarity: medium
- **R2. Use midcap-vs-largecap PE premium as a switch: avoid midcaps at 50-60% premium; prefer them when the premium turns to a discount**
  - Type: investing | Market: Nifty Midcap 150 vs Nifty 50 | Timeframe: years
  - Entry: Midcap premium <= 0 (discount) | Stop: n/a | Exit: Midcap premium >= 50% (number not given exact exit)
  - Conditions: Relative PE | Data needed: Index PE history
  - Testable: yes | Claim: Premium went 50-60% (Sep 2024) to -10% | Clarity: medium

**C. Forecasts to track**
- Positive outlook for Indian equities, especially large caps (time frame not given).

**D. Comment:** Gemini marked it useless, but the relative-valuation numbers give two testable allocation rules. Weak: PE basis (trailing/forward) not stated; China export number/date looks wrong.

### Video 10: Screener.in se Smallcap Multibagger Stocks kaise nikalein? | Step-by-Step guide | Screener Tutorial | Stocks Pathshala With Anshul | B528e2i5YSo
Useful: YES

**A. Key points**
1. ROCE > 20% and 3-yr average ROCE > 20%.
2. Sales growth 5 yr > 20% and 3 yr > 20%.
3. Profit growth 5 yr > 20% and 3 yr > 20%.
4. ROE > 18%.
5. Debt/Equity < 0.5.
6. 5-yr average operating profit margin > 10%.
7. 'ROE > 10% for asset efficiency' - almost certainly ROA > 10% (transcript may be wrong).
8. Promoter holding > 40%; public holding < 30%.
9. Then manually check business model, valuation, industry position, cash flow, promoter activity, recent results, future growth.
10. Market-cap cut-off for 'smallcap': number not given.

**B. Rules**
- **R1. Quality-growth screen: ROCE>20%, 3y avg ROCE>20%, sales growth 5y>20% and 3y>20%, profit growth 5y>20% and 3y>20%, ROE>18%, D/E<0.5, 5y avg OPM>10%, ROA>10% (heard as ROE 10%)**
  - Type: investing | Market: Indian smallcaps | Timeframe: years
  - Entry: Pass all filters, then manual review | Stop: number not given | Exit: number not given
  - Conditions: Market cap limit number not given | Data needed: Screener.in fundamentals, point-in-time
  - Testable: yes | Claim: Finds future multibaggers | Clarity: high
- **R2. Ownership filter: promoter holding > 40% and public holding < 30%**
  - Type: investing | Market: Indian stocks | Timeframe: years
  - Entry: Combine with quality screen | Stop: number not given | Exit: Exit if promoter falls below 40%? (number not given)
  - Conditions: Shareholding pattern | Data needed: Quarterly shareholding data
  - Testable: yes | Claim: none | Clarity: high
- **R3. Manual check after screen: business model, valuation, industry position, cash flow, promoter activity, recent results, growth runway**
  - Type: investing | Market: Indian stocks | Timeframe: years
  - Entry: Qualitative | Stop: number not given | Exit: number not given
  - Conditions: n/a | Data needed: Annual reports
  - Testable: no | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** Very clear, fully screenable. Weak: no valuation filter (high-growth names can be very expensive); trailing growth screens tend to buy after the growth has happened, so backtests need point-in-time data to avoid look-ahead and survivorship bias.

### Video 11: Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi | Upsurge Club | Bc9g4FzVJoo
Useful: YES

**A. Key points**
1. Do nothing in the first 15 minutes; only scan.
2. Look for stocks whose first 15-min candle is up 7%-10% from previous close and closes around 7-8% (big wick is weaker).
3. Prefer 20% circuit-band stocks; room to the next resistance usually 5-10% and below the circuit.
4. Average daily volume > 1 lakh shares (5,000-volume stocks rejected).
5. Hourly chart: price/1-hour candle above 200 EMA (200 EMA above acts as resistance).
6. Entry: next 15-min candle breaks first candle's high; target = next resistance.
7. Tools on 15-min: 9 EMA and Bollinger Bands; price usually pulls back to the 9 EMA before the next leg.
8. Stop: below 9 EMA (a close below = exit); stop 2-3% when 7% upside, never a stop bigger than the target.
9. 50% of first candle = boundary: trading below it means the trade won't work today; with a small ~7% first candle you can place the order near its 50% level.
10. First candle closing outside the upper Bollinger Band often runs back-to-back candles.
11. Books at least 4-6% intraday; sells around 15-16%, never waits for the 20% circuit.
12. CLAIMS: stocks can run up to 20% in a day; trades of 9%, 9.8%, 11% shown; example 6% gain vs 3% risk.
13. Usually 5 stocks on radar shrink to 1-3 after 15 minutes.

**B. Rules**
- **R1. Scan at 9:30: first 15-min candle closes >=7% (7-10%) above previous close, avg daily volume > 1 lakh shares, 20% circuit band, hourly close above 200 EMA**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 15 min
  - Entry: n/a (scan) | Stop: n/a | Exit: n/a
  - Conditions: Wick small (close near 7-8%) | Data needed: 15-min and hourly OHLCV, circuit bands, avg volume
  - Testable: yes | Claim: Such stocks can run up to 20% | Clarity: high
- **R2. Entry: buy when the 2nd (or later) 15-min candle breaks the first candle's high; target = next resistance (typically 5-10% from prev close)**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 15 min
  - Entry: Break of first 15-min high | Stop: Close below 15-min 9 EMA | Exit: Next resistance; min 4-6%; max ~15-16%
  - Conditions: Resistance must be below circuit limit | Data needed: 15-min OHLCV
  - Testable: yes | Claim: Trades of 9%, 9.8%, 11% shown | Clarity: high
- **R3. Stop sizing: stop 2-3% when upside to resistance is ~7%; never use a stop larger than the target (e.g. no 4% stop for 2% upside)**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 15 min
  - Entry: n/a | Stop: 2-3% | Exit: n/a
  - Conditions: Upside to resistance | Data needed: Resistance levels
  - Testable: yes | Claim: Example 6% gain vs 3% loss | Clarity: medium
- **R4. 50% rule: if price trades below 50% of the first 15-min candle, the setup is failing for the day; for a small ~7% first candle, place the buy near its 50% level**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 15 min
  - Entry: Limit near 50% of first candle (small candle case) | Stop: Below 50% = setup failed (info, not hard stop) | Exit: n/a
  - Conditions: First candle ~7% | Data needed: 15-min OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R5. If the first 15-min candle closes outside the upper Bollinger Band, expect consecutive momentum candles; hold while above 9 EMA**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 15 min
  - Entry: As above | Stop: Close below 9 EMA | Exit: Resistance
  - Conditions: BB settings number not given (default 20,2 assumed) | Data needed: 15-min OHLC
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** Most specific intraday momentum recipe in the packet; fully scannable. Weak: 'first 1-hour candle above 200 EMA' cannot be known at 9:30 (use previous hourly close); 7%+ gap-ups often fade, so test slippage and circuit-hit risk; results shown are hand-picked.

### Video 12: Trading Mistakes Explained | FOMO, Journal, Stop-Loss & Position Sizing | Vishal Malkan | Malkansview | CmCaUILm9U0
Useful: PARTLY

**A. Key points**
1. Standard view: invest in stocks with weekly RSI > 60 (his 'System One / ABCD'); exit if weekly RSI < 40.
2. No GTC with most Indian brokers: re-enter the stop-loss every morning at 9:00-9:15.
3. Position size by fixed rupee risk: e.g. Rs 10,000 risk / Rs 10 stop = 1,000 shares; wider stop -> fewer shares. (The 50 vs 25 share example in transcript is reversed - transcript may be wrong.)
4. Use cash, not futures, for small accounts: one futures lot can't be scaled to the stop.
5. Positional trades targeting 10-50% over weeks/months can be entered 1-2 days late; if price runs far above the stop, reduce quantity or skip.
6. Re-entry after 2 stop-outs only for top-rated setups (rating scale not defined).
7. Favourite setups: GFS, advanced GFS, cup pattern (definitions not given).

**B. Rules**
- **R1. Buy stocks with weekly RSI > 60; exit when weekly RSI < 40**
  - Type: positional | Market: Indian stocks | Timeframe: weekly
  - Entry: Weekly RSI crosses/above 60 | Stop: Weekly RSI < 40 | Exit: Weekly RSI < 40
  - Conditions: RSI length number not given (14 assumed) | Data needed: Weekly OHLC
  - Testable: yes | Claim: none | Clarity: high
- **R2. Quantity = fixed rupee risk per trade / (entry - stop); trade cash, not futures, when the lot size breaks the risk limit**
  - Type: other | Market: Indian stocks | Timeframe: any
  - Entry: n/a | Stop: Setup stop | Exit: n/a
  - Conditions: Example risk Rs 10,000 | Data needed: Prices
  - Testable: yes | Claim: none | Clarity: high
- **R3. Positional (10-50% target) entries may be taken up to 1-2 days late; if price has moved far from the stop, cut quantity to keep rupee risk constant or skip**
  - Type: positional | Market: Indian stocks | Timeframe: weeks-months
  - Entry: Late entry allowed 1-2 days | Stop: Original stop | Exit: Target 10-50%
  - Conditions: Target >= 10% | Data needed: Daily OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R4. After 2 consecutive stop-outs in the same stock, re-enter a 3rd time only for top-rated setups**
  - Type: positional | Market: Indian stocks | Timeframe: weeks
  - Entry: 3rd entry only on strong setup | Stop: Same | Exit: Same
  - Conditions: Rating scale number not given | Data needed: Trade log
  - Testable: partly | Claim: Winner covers two losses | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment:** Weekly RSI 60/40 is a cleaner cousin of video 5's monthly system; worth testing side by side. Rest is sizing hygiene; setups GFS/cup not defined here.

### Video 13: Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi | Josh Talks Hindi | DHaS5cGg42E
Useful: PARTLY

**A. Key points**
1. Beginners: avoid options/futures at first; trade cash F&O-listed stocks.
2. Flat open defined as gap of about 0.25%-0.35% (transcript garbled 'half percent... .25 to .35' - transcript may be wrong); on a flat open wait 15 min.
3. Tip fade: when a public recommendation is given, wait 5-10 min, then take the reverse trade with 1.5-2% stop (CLAIM: ~90% of such tips reverse).
4. Support/resistance flip: don't buy the breakout; wait for retest of the old level (example Rs 100 / Rs 80) and trade from there.
5. CLAIM: ~80% of breakouts fail, ~20% succeed.
6. Gap-up stock that falls back below previous-day high after 9:30 = short; gap-down stock that rises above previous-day low = long (stock should have moved 2-3% over the prior 2-3 days - transcript unclear).
7. Take top 5 gainers + top 5 losers; at 9:30 pick the one with OI up 7%; if none, wait 10 min and take one with OI up 4%; then wait 5 min and trade in its direction.
8. Stop 1.5-2%; no fixed target; trail with 13-period MA on 5-min (exit on 1 close below) or 8-period MA (exit after 2 consecutive closes below).
9. Avoid OI gainers that already ran 2-3 days; avoid shorting stocks already down 3-4 days.
10. Short-covering list at 9:20-9:30: pick stocks that fell 5-6 days in a row; buy when they hit day high.
11. 45-day homework: log top gainers/losers at 9:20 and again at 3:30 to see reversals.

**B. Rules**
- **R1. Fade public stock tips: 5-10 min after a recommendation, take the opposite side with a 1.5-2% stop**
  - Type: intraday | Market: NSE stocks | Timeframe: intraday
  - Entry: 5-10 min after tip, reverse direction | Stop: 1.5-2% | Exit: number not given
  - Conditions: Public tip time known | Data needed: Tip timestamps + 1-min data
  - Testable: partly | Claim: ~90% of tips reverse | Clarity: medium
- **R2. Breakout retest: after a resistance break do nothing; buy the first return to the broken level (and mirror for breakdowns: short the retest)**
  - Type: swing | Market: NSE stocks | Timeframe: intraday/swing
  - Entry: Retest of broken level | Stop: number not given | Exit: number not given
  - Conditions: Prior level touched repeatedly | Data needed: OHLC
  - Testable: yes | Claim: 80% of breakouts fail, 20% succeed | Clarity: medium
- **R3. Gap-up stock that trades back below previous-day high after 9:30 -> short; gap-down stock that trades back above previous-day low after 9:30 -> long**
  - Type: intraday | Market: NSE F&O stocks | Timeframe: 5 min
  - Entry: Cross of PDH/PDL after 9:30 | Stop: 1.5-2% | Exit: Trail 13-period 5-min MA
  - Conditions: Prior 2-3 day move 2-3% (unclear) | Data needed: Daily + 5-min OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R4. OI-gainer momentum: from top 5 gainers/losers pick the stock with OI +7% at 9:30 (or +4% by 9:40), wait 5 min, trade in its direction; stop 1.5-2%; trail 13-period 5-min MA (1 close below) or 8-period (2 closes below)**
  - Type: intraday | Market: NSE F&O stocks | Timeframe: 5 min
  - Entry: 5 min after selection | Stop: 1.5-2% | Exit: MA trail as described
  - Conditions: Skip if already ran 2-3 days (long) or fell 3-4 days (short) | Data needed: Intraday OI change, 5-min OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R5. Short-covering long: at 9:20-9:30, among short-covering stocks pick those that fell 5-6 days in a row; buy when they make a new day high**
  - Type: intraday | Market: NSE F&O stocks | Timeframe: 5 min
  - Entry: New day high | Stop: 1.5-2% | Exit: MA trail
  - Conditions: 5-6 consecutive down days | Data needed: OI + price (short-covering build-up), daily OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R6. Flat open (gap within ~0.25-0.35%): no trade in first 15 minutes**
  - Type: intraday | Market: Nifty/stocks | Timeframe: 15 min
  - Entry: After 9:30 | Stop: n/a | Exit: n/a
  - Conditions: Gap size | Data needed: Gap data
  - Testable: yes | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment:** Several concrete intraday filters (OI +7%/+4%, 13/8 MA trails, PDH/PDL re-entry) that are testable with intraday OI data. Weak: the transcript is messy (flat-open band, 2-3% prior move); the 90% and 80/20 claims are unsupported.

### Video 14: The Impossible Trades - Perfect Trading Strategy | Stock Learners | DtCvbAPZBGA
Useful: PARTLY

**A. Key points**
1. Idea: target major turning points (big R:R) instead of the middle of moves.
2. Mark levels from weekly candles (weekly low/high) as reversal zones.
3. Drop to 15-min at the zone; expect 1-3 stop-hunts before the real reversal.
4. If market keeps failing to break the previous high, it will likely break the low 1-3 times and then reverse.
5. After a strong reversal candle at the level, use any entry trigger (9/10 EMA, Bollinger, simple breakout).
6. CLAIM: Bitcoin trade gave ~6,700 points, ~1:2.5 R:R; promotion (broker, WhatsApp) skipped.

**B. Rules**
- **R1. Mark prior weekly candle lows/highs as reversal zones; at the zone on 15-min wait for a strong reversal candle, then enter on any trigger (9/10 EMA, BB, breakout); allow re-entry after 1-3 stop-hunts**
  - Type: swing | Market: Bitcoin, Nifty, any | Timeframe: weekly zone + 15 min
  - Entry: Strong reversal candle then trigger | Stop: Beyond zone extreme (number not given) | Exit: Big target (number not given); trail
  - Conditions: Price at weekly level | Data needed: Weekly + 15-min OHLC
  - Testable: partly | Claim: ~1:2.5 R:R; ~6,700 pts on Bitcoin | Clarity: low
- **R2. If price repeatedly fails to break the previous high, expect a break of the low 1-3 times, then a reversal up (fade the breakdown)**
  - Type: swing | Market: Any | Timeframe: 15 min
  - Entry: After the 1st-3rd low break fails | Stop: number not given | Exit: number not given
  - Conditions: Lower high structure | Data needed: 15-min OHLC
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment:** Mostly concept + promotion. The weekly-level + stop-hunt idea can be coded, but 'strong candle' and targets are undefined.

### Video 15: Iron Condor Options Trading Strategy - Best Explanation | Sky View Trading | Eg8IyTPoaQY
Useful: YES

**A. Key points**
1. Time decay: same 90 put worth 3.35-3.50 at 37 DTE vs 0.11-0.15 at 2 DTE.
2. Iron condor = sell OTM put + sell OTM call, buy further OTM put + call (defined risk).
3. Example: stock 75; sell 85C and 65P at 2 each, buy 90C and 60P at 1 each; net credit 2 ($200).
4. Max loss = wing width - credit (5 - 2 = 3, $300) = capital requirement.
5. Breakevens: short call + credit; short put - credit.
6. Strike selection: ~13% probability ITM on each side (or Delta), 5-point wings, same probability both sides (neutral).
7. Preferred 30-60 DTE at entry.
8. Far strikes = high win rate but poor R:R (credit 101 vs max loss 399); moving strikes 10 points closer raised credit to 170.
9. Near expiry the condor was worth 0.01 - close it or let it expire.

**B. Rules**
- **R1. Iron condor: sell call and put each at ~13% probability ITM (approx. delta 0.13), buy wings 5 points further OTM, 30-60 DTE, same probability on both sides**
  - Type: options | Market: US stocks/ETFs; adaptable to Nifty | Timeframe: 30-60 DTE
  - Entry: Single 4-leg order for net credit | Stop: Max loss = width - credit | Exit: Close near zero (e.g. 0.01) or expire
  - Conditions: Neutral view | Data needed: Option chain with POP/delta, IV
  - Testable: yes | Claim: High probability of profit | Clarity: high
- **R2. Risk math: max loss = wing width - credit; breakevens = short call + credit and short put - credit; size by max loss**
  - Type: options | Market: Any | Timeframe: n/a
  - Entry: n/a | Stop: Width - credit | Exit: n/a
  - Conditions: n/a | Data needed: Premiums
  - Testable: yes | Claim: none | Clarity: high
- **R3. Strike distance trade-off: far strikes give ~1:4 reward:risk (101 vs 399); moving shorts 10 points closer raised credit to 170 - test which distance maximises expectancy**
  - Type: options | Market: Any | Timeframe: 30-60 DTE
  - Entry: Compare strike distances | Stop: Width - credit | Exit: Expiry/early close
  - Conditions: n/a | Data needed: Historical option chains
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** Textbook but clean. For Nifty use a delta ~0.13-0.15 proxy and weekly/monthly expiries; note SEBI lot sizes and gap risk. Weak: no adjustment/stop rule beyond max loss.

### Video 16: Loss lena seekho, paisa apne aap aayega | Mark Douglas | Trading Psychology Hindi | Trading Psychology Hindi | GMHjEjK8coU
Useful: NO
Generic psychology (accept losses, no revenge trade, '90% traders fail') with no testable number or condition.

### Video 17: (title not given) | (not given; presenter: Aashna Tyagi, 'The Market Navigator') | HiEXxwlbLqQ
Useful: YES

**A. Key points**
1. Direction-agnostic option structure: buy 2 lots ATM, sell 1 lot ITM with premium ~2x the ATM premium (net roughly zero) = ratio backspread.
2. BankNifty example: ATM call (heard '467', likely 46,700) premium 532 -> sell 1 lot ITM 45,900 call around 1,000-1,060; put side ITM premium ~934.
3. Margin ~Rs 35,000; profit unlimited in one direction; max loss at expiry in the middle (heard '35%' - transcript may be wrong); put-side example max loss 3.8% for the day.
4. Never build on expiry day; keep at least 4-5 days to expiry; if current expiry is within 2-3 days use the next expiry (example: built 14 Mar for 20 Mar = 6 days).
5. Enter ~9:16; check direction at 10:30; exit if market goes against the side.
6. Take-profit 5%, stop-loss 2% (on margin/capital - basis not stated) whichever comes first; 10:30 time-check.
7. CLAIM: wins ~5-6%, losses ~2%; profitable even at 50% hit rate; better at 60%.
8. Option to convert to 'no-loss' by closing the long leg and buying a further strike (details unclear).

**B. Rules**
- **R1. Ratio backspread: at ~9:16 buy 2 lots ATM option and sell 1 lot ITM option of the same type whose premium is ~2x ATM (net near zero); calls for up view, puts for down view**
  - Type: options | Market: BankNifty/Nifty | Timeframe: intraday, 4+ DTE
  - Entry: 9:16 AM | Stop: 2% of margin | Exit: 5% profit or 10:30 if direction is against
  - Conditions: Direction guess required (50% assumed) | Data needed: Intraday option prices, margin
  - Testable: yes | Claim: Win 5-6% vs loss 2%; positive at 50% hit rate | Clarity: high
- **R2. Expiry selection for backspread: never on expiry day; need >=4-5 days to expiry; if current expiry is within 2-3 days use the next one**
  - Type: options | Market: BankNifty/Nifty | Timeframe: n/a
  - Entry: Choose expiry with >=4-5 DTE | Stop: n/a | Exit: n/a
  - Conditions: DTE | Data needed: Expiry calendar
  - Testable: yes | Claim: Max loss sits at expiry near strikes | Clarity: high
- **R3. Time stop: if by 10:30 the market is moving against the side of the backspread, close it (approx. 2.9-3% loss seen in example)**
  - Type: options | Market: BankNifty/Nifty | Timeframe: intraday
  - Entry: n/a | Stop: 10:30 time check | Exit: 10:30
  - Conditions: Opposite direction at 10:30 | Data needed: 1-min option data
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment:** New: a cheap, defined way to buy direction with low premium outlay plus a clear 5%/2%/10:30 exit triangle. Weak: BankNifty weekly expiries were discontinued (Nov 2024), so the example is from an old period; the % basis (margin vs capital) is unclear; the strategy is long vega, so IV crush is a risk.

### Video 18: Top 4 BESS Stocks in India | Battery Energy Storage Stocks | 2026 Analysis | Equity Decoder - Shashank Jha | MoH0YNCtClI
Useful: PARTLY

**A. Key points**
1. BESS value chain: raw materials/chemicals (Himadri Chemicals, Gujarat Fluoro, Neogen named) -> cells -> modules/packs -> EPC/integrators -> recyclers.
2. Advait Energy (name as heard): building a 2.5 GW BESS factory, maybe 5 GW in 18-20 months; TTM revenue Rs 775 cr, management guides ~Rs 1,100 cr (~42% growth in next 3 quarters); BESS could add ~Rs 1,500 cr revenue in FY28; PE 12.5; guided growth 30-40% (maybe 70%).
3. Another company: single ~1 GW order; current ~1,900 MWh, target 20 GWh BESS capacity.
4. Battery-chemicals company (name not clear): TTM revenue Rs 926 cr; FY28 legacy Rs 1,100-1,200 cr at 19% +/- 1% margin; battery chemicals Rs 2,400-2,900 cr; total ~Rs 3,500 cr+; TTM margin 17% -> 19-20%; '4x revenue jump' possible; an issue at Rs 2,255 vs CMP Rs 396 called 'support' (numbers inconsistent - transcript may be wrong).
5. Telecom + BESS company (name garbled 'पेथ डिजिटक'): PE 11, can grow 40% CAGR; target 10 GW; build-own-operate + container sales; 1 GW per year needs ~Rs 1,000 cr capex; revenue 3-4x and PAT ~3x in 2-2.5 years (CLAIM).

**B. Rules**
- **R1. Theme screen: BESS value-chain companies with PE <= ~12 and guided growth >= 30-40% (PEG < 0.5) = accumulate**
  - Type: investing | Market: Indian small/midcaps | Timeframe: 1-3 years
  - Entry: Accumulate on valuation + guidance | Stop: number not given | Exit: Track guidance delivery (number not given)
  - Conditions: Management guidance credibility | Data needed: Financials, guidance, order books
  - Testable: partly | Claim: PE 11-12.5 with 30-40% growth is cheap | Clarity: medium
- **R2. Track management BESS capacity and revenue guidance quarterly (e.g. 2.5 GW plant, Rs 775 cr -> Rs 1,100 cr, FY28 Rs 1,500 cr BESS); exit if guidance is missed**
  - Type: investing | Market: BESS stocks | Timeframe: quarterly
  - Entry: n/a | Stop: Guidance miss | Exit: number not given
  - Conditions: Execution | Data needed: Quarterly results, concalls
  - Testable: partly | Claim: Revenue 3-4x, PAT 3x in 2-2.5 yrs | Clarity: medium

**C. Forecasts to track**
- Advait Energy: revenue ~Rs 1,100 cr within 3 quarters of video; BESS revenue potential ~Rs 1,500 cr in FY28.
- Battery-chemicals company: FY28 revenue ~Rs 3,500 cr+ (legacy 1,100-1,200 cr + battery chem 2,400-2,900 cr), margin 19-20%.
- Telecom+BESS company: revenue 3-4x and PAT ~3x within 2-2.5 years; 10 GW capacity target.
- BESS company with 1,900 MWh: target 20 GWh capacity (date not given).

**D. Comment:** Useful as a theme watchlist with numbers to track against results. Weak: everything rests on management guidance; company names are garbled; the Rs 2,255 vs Rs 396 'support' cannot both be right.

### Video 19: NIFTY & BANK NIFTY ANALYSIS FOR TOMORROW | FRIDAY MARKET | 4 DECEMBER 2026 | Dev Invisible Trading | R7J8worMZS8
Useful: PARTLY

**A. Key points**
1. Nifty ~25,613 with an open gap on the chart; resistance would be tested a 3rd time.
2. If market opens flat, trade the side on which the current range breaks.
3. Warning example of option chasing: premium 100 -> 120, entry 128, planned stop 112, premium falls to 80 (slippage/gap risk).
4. Bitcoin fell ~15% 'today'; psychological support 50,000.
5. Rest is filler and channel talk.

**B. Rules**
- **R1. On a flat open, trade in the direction the prior range breaks; treat a 3rd test of resistance as important**
  - Type: intraday | Market: Nifty | Timeframe: intraday
  - Entry: Range break after flat open | Stop: number not given | Exit: number not given
  - Conditions: Flat open; range number not given | Data needed: Nifty 5-min
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- 3 Dec 2026 (for 4 Dec): Nifty ~25,613 reference; resistance being tested for a 3rd time.
- 3 Dec 2026: Bitcoin psychological support 50,000 after ~15% fall.

**D. Comment:** Little substance; no levels given beyond 25,613. Option-chasing example is a reminder that stops in premiums can gap.

### Video 20: Nifty Prediction & Sensex Analysis for Tomorrow & market news | 4th December 2026 | RBI POLICY p2 | Marketguide Trading Academy | Sb3r2XHrKzg
Useful: PARTLY

**A. Key points**
1. RBI policy 4 Dec 2026; 'X strategy' for events.
2. Pattern: 15-25 min after the repo-rate announcement the market usually gives a spike/dip in the opposite direction first.
3. Buy very cheap OTM premiums (risk ~Rs 15) on event day: either the market pays big or you lose only the premium.
4. Nifty ~25,600; watching 26,000 CE at Rs 62 and 25,300 PE at Rs 44 (25,200 PE also mentioned).
5. Gap-up: on the CE, look for a pullback that holds above 62 then continuation; below 62 = stop; or wait for a breakdown failure and then trade the reversal.
6. Gap-down: same with the PE around Rs 44.
7. Aim for 2x-5x premium; 10-15% scalps in options not worth it.
8. CLAIMS: earlier call 40-50 -> 450; 30 -> 230; 4-5 trades a week go 3-4x; stops of '510 points' (likely 5-10 - transcript may be wrong); Sensex 83,400 call earlier.

**B. Rules**
- **R1. RBI policy day: expect a move opposite to the eventual direction 15-25 min after the repo announcement; trade the reversal after that spike**
  - Type: options | Market: Nifty weekly options | Timeframe: intraday
  - Entry: After 10:15-10:25 counter-spike fails | Stop: number not given | Exit: 2x-5x premium
  - Conditions: Scheduled RBI announcement | Data needed: RBI dates, Nifty 1-min
  - Testable: yes | Claim: Opposite-side spike happens 'every time' | Clarity: medium
- **R2. Event day: buy far-OTM CE/PE costing ~Rs 15-60; on gap-up buy CE pullback that holds above the opening reference premium (e.g. 26,000 CE at 62); on gap-down use PE (e.g. 25,300 PE at 44)**
  - Type: options | Market: Nifty weekly options | Timeframe: intraday
  - Entry: Pullback holding above reference premium, then continuation | Stop: Premium below reference (62/44) | Exit: 2x-5x premium
  - Conditions: Gap direction decides CE vs PE | Data needed: Option 1-min premiums
  - Testable: yes | Claim: 40-50 -> 450; 30 -> 230 | Clarity: medium
- **R3. Breakdown-failure entry: if the premium first breaks below its reference and then recovers above it, trade the reversal**
  - Type: options | Market: Nifty weekly options | Timeframe: intraday
  - Entry: Recovery above reference after breakdown | Stop: Fresh low | Exit: number not given
  - Conditions: Event day | Data needed: Option 1-min premiums
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- 4 Dec 2026 (RBI policy): opposite-direction spike 15-25 min after repo announcement, then main move; Nifty ~25,600, watch 26,000 CE (Rs 62) and 25,300 PE (Rs 44).

**D. Comment:** Pairs with video 1's 'wait until after 10:00' rule; the 15-25 min counter-move is a precise, testable event claim. Weak: performance claims are cherry-picked comment-section results; channel promotion removed.

## 1. Top 10 most promising rules
1. V5 R1-R3 - Monthly RSI 60-65 entry + two-step 20 EMA exit + Nifty RSI<40 filter: fully specified, monthly data only, easy to backtest.
2. V11 R1-R2 - First 15-min candle >=7%, vol >1 lakh, above hourly 200 EMA, buy break of first-candle high, 9 EMA stop: precise intraday scan.
3. V10 R1-R2 - Screener quality-growth + ownership filters: every threshold numeric; point-in-time test possible.
4. V4 R2 - Weekly-open AVWAP trend/retest: objective anchor, works on any intraday timeframe.
5. V2 R4 - India VIX below its 200 DMA as a regime filter for buying dips: simple, long history available.
6. V20 R1 + V1 R1 - RBI policy days: no trade before 10:00, then fade the 15-25 min counter-spike: clean event study.
7. V3 R1 - First 150-200 pt Nifty gap-down after a multi-week rally gets bought: testable event rule.
8. V8 R2 (fixed for CE/PE) - FII index futures/options net positioning as next-day bias: free NSE data, claim of 82-90% to verify.
9. V13 R4 - OI-gainer (+7% at 9:30 / +4% by 9:40) momentum with 1.5-2% stop and 13-period 5-min MA trail: specific numbers.
10. V17 R1-R3 - Ratio backspread with 5% TP / 2% SL / 10:30 time-stop and >=4-5 DTE: defined, low-cost directional structure.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_03,1dluTPn8HRA,"Positive, Negative or Neutral? Key Triggers for Indian Market Today | Anil Singhvi",R1: No fresh directional Nifty/BankNifty intraday trade between 9:15 and 10:00 on days with a scheduled 10:00 AM RBI policy announcement; ignore pre-open VIX/PCR/FII signals that day,intraday,"Nifty, BankNifty",intraday (1-5 min),"Only after the 10:00 announcement, in direction of post-event move (trigger number not given)",number not given,Intraday close (Gemini's 15:15 is not from the video),RBI policy day with 10:00 announcement,RBI policy calendar; 1-min index data,yes,Pre-open triggers lose predictive value on policy days,high
Packet_2026-12-06_03,1dluTPn8HRA,"Positive, Negative or Neutral? Key Triggers for Indian Market Today | Anil Singhvi","R2: When Nifty trades 25,900-26,000 and combined weekly+monthly 26,000 CE OI is very large (~2 crore shares as stated), treat 26,000 as a cap: no fresh longs, range/short bias",options,Nifty,intraday to swing,"Short/sell-call or range strategy near 25,900-26,000","Daily close above 26,000","Target number not given; invalidated by close above 26,000","Repeated stalling at 25,900-26,000 + highest CE OI at 26,000",NSE option chain OI by strike (weekly+monthly),yes,Highest call-OI strike acts as resistance,medium
Packet_2026-12-06_03,1dluTPn8HRA,"Positive, Negative or Neutral? Key Triggers for Indian Market Today | Anil Singhvi","R3: Follow crude trends that are backed by inventory/production data (e.g. 4 straight weeks of global inventory build, record US output); fade crude spikes driven only by geopolitical news",macro,Crude oil (Brent/WTI); India macro bias,weeks to months,Bias with trend confirmed by inventory build 4 weeks in a row (number not given for price trigger),number not given,number not given,Inventory build >=4 consecutive weeks; record production; normal shipping flows,"EIA weekly inventories, OPEC/IEA data, Brent daily",partly,"Fundamental crude trends are durable, war spikes temporary",medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,"R1: If Brent > $85/bbl AND USDINR near life high (~96), do not build aggressive fresh index longs; book profit/hedge near resistance; resume when crude < $78 and INR stabilises",macro,"Nifty, broad Indian equity",positional,Pause fresh longs; hedge/book profit at resistance,number not given,Re-enable longs when crude < $78 and rupee stable,Brent > 85; USDINR at/near record,"Brent daily, USDINR daily, Nifty daily",yes,Crude + rupee weakness cap rallies,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,"R2: Do not trust a Bank Nifty breakout above major resistance (e.g. 58,300) while crude > $78; take fresh breakout buys only when crude < $75-78",positional,BankNifty,swing,Crude < 75-78 and BankNifty breaks resistance -> buy; crude > 78 near resistance -> fade,300 pts above resistance for fades (Gemini only - unverified),"Swing support 56,550-56,850 (Gemini only - unverified)",Crude level filter,"Brent daily, BankNifty daily",yes,Crude must fall to 75-78 for BankNifty breakout,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,R3: Nifty futures closing at >=25-30 pt discount to spot = short build-up; next day sell pullbacks until premium returns,futures,Nifty futures,1 day,"Short on pullback into resistance (15 Jul 2026 levels: 24,125-24,250)","24,325","Target 23,965-24,000",Previous close: futures discount 25-30+ pts (example -28 to -30),Daily futures and spot close; days to expiry; dividend calendar,yes,Futures discount signals bearish positioning,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,"R4: While India VIX closes below its 200 DMA (~14.40), expect no structural crash; buy dips at support",swing,Nifty,swing,Buy at support (e.g. Nifty 50 DMA / swing low),50-70 pts below support (Gemini only - unverified),Resistance / swing high,VIX daily close < VIX 200 DMA,"India VIX daily, Nifty daily",yes,Crash risk low while VIX < 200 DMA,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,R5: ICICI Bank: sell/book profit in 1430-1445 band; accept breakout only on sustained close above 1445,swing,ICICI Bank (cash/futures),8-12 sessions,Sell at 1430-1445,Daily close above 1445 (Gemini says 1455),Target 1345 (5.5%-9% fall),Price in 1430-1445 band,ICICI daily OHLC,yes,"4 reversals in 9 months from 1430-1445, each 5.5%-9% down within 8-12 sessions",high
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,R6: Reliance: no fresh long while below 50 DMA (~1330); buy only after daily close above 50 DMA; below 1290 expect more selling,swing,Reliance,swing,Daily close > 50 DMA,number not given (Gemini's 2% below 50 DMA is unverified),Swing high or stop,50 DMA gate; 1290 breakdown level,"Reliance daily OHLC, 50 DMA",yes,Below 50 DMA = sideways to negative,high
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,R7: Scanner version of Blue Star setup: inverse H&S breakout + close above 100 DMA + break of 2-month swing high + volume and delivery % above recent average -> positional long,positional,Indian cash stocks,"daily, weeks",Close after breakout satisfying all conditions,1677 for Blue Star (general: number not given),1890 for Blue Star (general: number not given),All four filters on same candle,"Daily OHLCV, delivery %, 100 DMA",partly (H&S needs pattern definition),none,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,"R8: Three-stakeholder test: highest conviction when employees, customers and direct competitors (e.g. peer AMCs in anchor book) all own the stock",investing,IPOs / Indian stocks,years,Check anchor list + ESOP/customer holdings,number not given,number not given (Gemini's 3-5 yrs is unverified),All three groups invested,"IPO anchor allocation lists, shareholding",partly,none,medium
Packet_2026-12-06_03,3MBQbec6ri4,First Trade 15th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News,R9: Indian IT gap-down caused only by a non-Accenture US tech crash (e.g. IBM -25% as stated) = contrarian buy; track Accenture results instead,swing,Indian IT stocks,days to weeks,Buy panic gap-down,number not given,Mean reversion (number not given),"Trigger is IBM/hardware-legacy news, not Accenture","US tech earnings dates, Nifty IT daily",partly,Indian IT mirrors Accenture,medium
Packet_2026-12-06_03,3mjjj68McJk,First Trade 18th November 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R1: After a multi-week one-way Nifty rally, the first 150-200 pt gap-down open: buy the first dip at support, avoid shorting",intraday,Nifty,intraday,"First confirmation candle at support (18 Nov 2026: 25,150-25,250)",Day low / 50-70 pts (Gemini only - unverified),Previous close or 70-100 pt bounce (Gemini only - unverified),Rally length number not given; gap 150-200 pts; first gap-down after rally,"Nifty 1-min/daily, gap history",yes,First gap-down after a rally gets bought,medium
Packet_2026-12-06_03,3mjjj68McJk,First Trade 18th November 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R2: When copper makes a sharp multi-session fall / multi-month low, avoid longs in cable stocks (Polycab, KEI) and sell bounces",swing,"Polycab, KEI",swing,Short at resistance/intraday bounce after copper breakdown,Above recent swing high,Support (number not given),Copper multi-session decline,"LME/MCX copper daily, stock daily",yes,Falling copper hurts cable margins (inventory loss),medium
Packet_2026-12-06_03,3mjjj68McJk,First Trade 18th November 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R3: While spot gold is in a downtrend after breaking major support, avoid longs in gold-loan NBFCs (Muthoot, Manappuram)",swing,"Muthoot Finance, Manappuram",swing,No longs / short bias after gold breakdown,Stock swing high,When gold reclaims key MA/resistance (number not given),Gold below key support,"Gold daily, NBFC daily",yes,Lower collateral value slows gold-loan growth,medium
Packet_2026-12-06_03,3mjjj68McJk,First Trade 18th November 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R4: When PE/foreign promoter sells its whole remaining stake in a clean-up block deal and institutions absorb it, accumulate near the block floor price",investing,Indian stocks,2-3 years (Gemini),Near block-deal floor price / consolidation base,8-10% below floor on weekly close (Gemini only - unverified),2x re-rating (Gemini only - unverified),Remaining stake fully exited (10-15% per Gemini),"NSE/BSE block deal data, shareholding",partly,Overhang removal triggers re-rating,medium
Packet_2026-12-06_03,6aBAlzUkVHc,Anchored VWAP Explained Using Historical Nifty Charts,R1: Swing-anchored AVWAP retest: in an uptrend anchor at the latest swing low and buy the pullback to it; in a downtrend anchor at the swing high and short the rally to it,swing,"Nifty, stocks",any (daily/hourly),Touch of AVWAP from the trend side,Just beyond AVWAP (buffer number not given),Target number not given (example ~6:1 R:R),Trend defined (number not given - suggest price above/below 50 DMA),OHLCV with volume,yes,~6:1 R:R in example,high
Packet_2026-12-06_03,6aBAlzUkVHc,Anchored VWAP Explained Using Historical Nifty Charts,"R2: Weekly-open AVWAP: anchor AVWAP at Monday's open; if price is above it trade long on every 15m/30m/1h pullback to it, if below short every retest",intraday,"Nifty, BankNifty, stocks","15m-1h, intra-week",Pullback/retest of weekly AVWAP,Opposite side of AVWAP,Target number not given (intraday or end of week),Side of weekly AVWAP decides direction,Intraday OHLCV,yes,none,high
Packet_2026-12-06_03,6aBAlzUkVHc,Anchored VWAP Explained Using Historical Nifty Charts,R3: Event AVWAP: anchor at a candle with exceptional volume (earnings/news); trade the first retest of that AVWAP in the event's direction,swing,"Stocks, indices",daily/intraday,Retest of event AVWAP,Just beyond AVWAP,Target number not given,Volume spike threshold number not given (suggest >=2x 20-day avg - tester's choice),"OHLCV, earnings dates",yes,none,medium
Packet_2026-12-06_03,6aBAlzUkVHc,Anchored VWAP Explained Using Historical Nifty Charts,R4: Do not enter when price is extended far from the relevant AVWAP; wait for return to AVWAP,other,All,any,Only at AVWAP,n/a,n/a,Extension threshold number not given,OHLCV,partly,none,medium
Packet_2026-12-06_03,700AfCmKQ0M,Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks,"R1: At month-end, select stocks with monthly RSI(14) between 60 and 65; buy next month on a break of the signal month's high",positional,Indian stocks,monthly,Buy-stop at signal-month high,Monthly 20 EMA (initial risk),See 20 EMA two-step exit,RSI 60-65 at monthly close,"Monthly OHLC, RSI(14), 20 EMA",yes,2x-4x multi-year returns,high
Packet_2026-12-06_03,700AfCmKQ0M,Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks,R2: Two-step exit: exit only when a month closes below the 20 EMA AND the following month trades below that month's low,positional,Indian stocks,monthly,n/a,n/a,Break of low of the first monthly close below 20 EMA,Both conditions required,"Monthly OHLC, 20 EMA",yes,Reduces whipsaw exits,high
Packet_2026-12-06_03,700AfCmKQ0M,Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks,R3: Regime filter: no new long entries while Nifty monthly RSI < 40; keep existing holdings under the normal exit,positional,Nifty filter for stocks,monthly,Entries off while Nifty monthly RSI < 40,n/a,Existing positions per 20 EMA rule,Nifty monthly RSI,Nifty monthly OHLC,yes,none,high
Packet_2026-12-06_03,700AfCmKQ0M,Buy Stocks & Hold for 2X-3X? | This RSI + Moving Average Strategy Finds Momentum Stocks,R4: Max 5 new stocks per month; quantity = capital x risk% (0.25/0.5/1/1.5%) / (entry - 20 EMA),positional,Indian stocks,monthly,Top 5 candidates (ranking number not given),Entry - 20 EMA distance,System exit,Max 5 new per month,"Capital, prices, 20 EMA",yes,none,high
Packet_2026-12-06_03,8WaINwkwnRo,First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News,R1: Cash market reference price is set at 3:31 PM; use it as the benchmark for closing-session orders,other,NSE cash,daily close,Closing-session orders vs 3:31 reference,n/a,n/a,New closing-session regime,NSE circular; tick data 3:15-4:00,no (market-structure fact - verify),none,medium
Packet_2026-12-06_03,8WaINwkwnRo,First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R2: Closing session: market+limit orders 3:31-3:36, limit only 3:36-3:38, random end between 3:38-3:40",other,NSE cash,daily close,Place orders in the right window,n/a,n/a,New closing-session regime,NSE circular,no (fact - verify),none,medium
Packet_2026-12-06_03,8WaINwkwnRo,First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News,"R3: Expiry days: index derivatives stop at 3:30 PM, stock derivatives at 3:45 PM - square off before the cut-off",options,NSE F&O,expiry day,n/a,n/a,Mandatory exit before cut-off,Expiry day,NSE circular,no (fact - verify),none,medium
Packet_2026-12-06_03,8WaINwkwnRo,First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News,R4: Post-closing session 3:50-4:00 PM accepts limit orders at the closing price,other,NSE cash,post-close,Limit orders 3:50-4:00,n/a,n/a,n/a,NSE circular,no (fact - verify),none,medium
Packet_2026-12-06_03,8WaINwkwnRo,First Trade 16th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News,R5: Use the extra 3:30-3:45 PM volume on expiry days for short-term trades (Gemini's '2x average volume' trigger is not from the video),intraday,NSE stocks/F&O,last 15 min,Volume trigger number not given,number not given,Before 3:45,Expiry day,1-min volume 3:15-3:45,partly,Extra 15 min adds useful volume,low
Packet_2026-12-06_03,8ZW7_NrLjkE,Day 17 || Nifty 50 Expiry Trading || Scalping series,"R1: Expiry day: if Nifty breaks its opening intraday high before 9:30, look for a failed-breakout reversal short (buy put)",options,Nifty weekly options,"1-5 min, expiry day",After breakout fails (confirmation number not given),Above breakout high (10-15 pts per Gemini - unverified),Intraday low (Gemini's 200-300 pts looks wrong),Before 9:30; expiry day,"Nifty 1-min, option premiums",yes,none,low
Packet_2026-12-06_03,8ZW7_NrLjkE,Day 17 || Nifty 50 Expiry Trading || Scalping series,R2: Short scalp when a red candle closes below the EMA (Gemini: 20 EMA on 5-min) while price stays under it,intraday,Nifty futures / puts,5 min (per Gemini),Close of red candle below EMA,Above the EMA / recent high (Gemini's '50 pts below entry' is the wrong side for a short),Intraday low,Price below EMA,Nifty 5-min,yes,none,low
Packet_2026-12-06_03,8ZW7_NrLjkE,Day 17 || Nifty 50 Expiry Trading || Scalping series,"R3: On expiry, add to the short when put premium is noticeably cheap vs calls (threshold number not given; Gemini's >10% is unverified)",options,Nifty weekly options,expiry day,Add puts at market,Original stop,Same as original,Cheap put premium,Option chain tick data,partly,none,low
Packet_2026-12-06_03,8ZW7_NrLjkE,Day 17 || Nifty 50 Expiry Trading || Scalping series,R4: Exit the whole scalp when price reaches the intraday low (target) or crosses back over the EMA (stop),intraday,Nifty,1-5 min,n/a,EMA cross back,Intraday low,Open scalp,Nifty 1-min,yes,none,medium
Packet_2026-12-06_03,8b9KRv_0jx8,How to Become MASTER in Market Trend Analysis? FII DII data analysis | FII DII activity,"R1: Each evening (~6:30 PM) download NSE participant-wise data and compute net = buy - sell contracts for index fut, index opt, stock fut, stock opt",other,"Nifty, BankNifty",daily,n/a,n/a,n/a,n/a,NSE participant-wise OI / volume files,yes,none,high
Packet_2026-12-06_03,8b9KRv_0jx8,How to Become MASTER in Market Trend Analysis? FII DII data analysis | FII DII activity,"R2: If FII net (index futures + index options) > 0, bullish bias next day: go long Nifty at 9:15-9:30; if < 0, short",futures,"Nifty, BankNifty futures",1 day,Market open 9:15-9:30 in bias direction,number not given (Gemini's 0.5-1% is not from video),Intraday close (number not given),Sign of net position,"NSE participant data, Nifty daily",yes,82-90% accuracy,medium
Packet_2026-12-06_03,8b9KRv_0jx8,How to Become MASTER in Market Trend Analysis? FII DII data analysis | FII DII activity,"R3: Increase bias when stock-derivative net and heavyweight stocks (Reliance, HDFC) agree with the index signal",futures,Nifty,1 day,Add size when aligned,number not given,Same as base,Stock F&O net same sign,"Participant data, stock-level OI",partly,Heavyweights move index more than index futures,medium
Packet_2026-12-06_03,8b9KRv_0jx8,How to Become MASTER in Market Trend Analysis? FII DII data analysis | FII DII activity,R4: Combine cash-market net (FII/DII) with derivative net; trade only when combined sign is clear,futures,Nifty,1 day,Combined sign,number not given,Intraday,Combined net sign,NSE FII/DII cash data + participant data,yes,none,medium
Packet_2026-12-06_03,8jcafRekxZA,"Are Indian Markets Cheap, Reasonable or Expensive? | Market Outlook | HDFC Mutual Fund",R1: Overweight large caps when Nifty PE is >=10% below its 10-year average (example 17-18x),investing,Nifty / large-cap funds,years,Nifty PE <= 0.9 x 10-yr avg,number not given,Exit/underweight threshold number not given,Valuation only,Nifty PE history (NSE),yes,Lower valuations + earnings growth = positive returns,medium
Packet_2026-12-06_03,8jcafRekxZA,"Are Indian Markets Cheap, Reasonable or Expensive? | Market Outlook | HDFC Mutual Fund",R2: Use midcap-vs-largecap PE premium as a switch: avoid midcaps at 50-60% premium; prefer them when the premium turns to a discount,investing,Nifty Midcap 150 vs Nifty 50,years,Midcap premium <= 0 (discount),n/a,Midcap premium >= 50% (number not given exact exit),Relative PE,Index PE history,yes,Premium went 50-60% (Sep 2024) to -10%,medium
Packet_2026-12-06_03,B528e2i5YSo,Screener.in se Smallcap Multibagger Stocks kaise nikalein? | Step-by-Step guide | Screener Tutorial,"R1: Quality-growth screen: ROCE>20%, 3y avg ROCE>20%, sales growth 5y>20% and 3y>20%, profit growth 5y>20% and 3y>20%, ROE>18%, D/E<0.5, 5y avg OPM>10%, ROA>10% (heard as ROE 10%)",investing,Indian smallcaps,years,"Pass all filters, then manual review",number not given,number not given,Market cap limit number not given,"Screener.in fundamentals, point-in-time",yes,Finds future multibaggers,high
Packet_2026-12-06_03,B528e2i5YSo,Screener.in se Smallcap Multibagger Stocks kaise nikalein? | Step-by-Step guide | Screener Tutorial,R2: Ownership filter: promoter holding > 40% and public holding < 30%,investing,Indian stocks,years,Combine with quality screen,number not given,Exit if promoter falls below 40%? (number not given),Shareholding pattern,Quarterly shareholding data,yes,none,high
Packet_2026-12-06_03,B528e2i5YSo,Screener.in se Smallcap Multibagger Stocks kaise nikalein? | Step-by-Step guide | Screener Tutorial,"R3: Manual check after screen: business model, valuation, industry position, cash flow, promoter activity, recent results, growth runway",investing,Indian stocks,years,Qualitative,number not given,number not given,n/a,Annual reports,no,none,medium
Packet_2026-12-06_03,Bc9g4FzVJoo,Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi,"R1: Scan at 9:30: first 15-min candle closes >=7% (7-10%) above previous close, avg daily volume > 1 lakh shares, 20% circuit band, hourly close above 200 EMA",intraday,NSE cash stocks,15 min,n/a (scan),n/a,n/a,Wick small (close near 7-8%),"15-min and hourly OHLCV, circuit bands, avg volume",yes,Such stocks can run up to 20%,high
Packet_2026-12-06_03,Bc9g4FzVJoo,Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi,R2: Entry: buy when the 2nd (or later) 15-min candle breaks the first candle's high; target = next resistance (typically 5-10% from prev close),intraday,NSE cash stocks,15 min,Break of first 15-min high,Close below 15-min 9 EMA,Next resistance; min 4-6%; max ~15-16%,Resistance must be below circuit limit,15-min OHLCV,yes,"Trades of 9%, 9.8%, 11% shown",high
Packet_2026-12-06_03,Bc9g4FzVJoo,Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi,R3: Stop sizing: stop 2-3% when upside to resistance is ~7%; never use a stop larger than the target (e.g. no 4% stop for 2% upside),intraday,NSE cash stocks,15 min,n/a,2-3%,n/a,Upside to resistance,Resistance levels,yes,Example 6% gain vs 3% loss,medium
Packet_2026-12-06_03,Bc9g4FzVJoo,Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi,"R4: 50% rule: if price trades below 50% of the first 15-min candle, the setup is failing for the day; for a small ~7% first candle, place the buy near its 50% level",intraday,NSE cash stocks,15 min,Limit near 50% of first candle (small candle case),"Below 50% = setup failed (info, not hard stop)",n/a,First candle ~7%,15-min OHLC,yes,none,medium
Packet_2026-12-06_03,Bc9g4FzVJoo,Find High Momentum Stocks In First 15 Minutes! | Ft. Rashed Kazi,"R5: If the first 15-min candle closes outside the upper Bollinger Band, expect consecutive momentum candles; hold while above 9 EMA",intraday,NSE cash stocks,15 min,As above,Close below 9 EMA,Resistance,"BB settings number not given (default 20,2 assumed)",15-min OHLC,yes,none,medium
Packet_2026-12-06_03,CmCaUILm9U0,"Trading Mistakes Explained | FOMO, Journal, Stop-Loss & Position Sizing | Vishal Malkan",R1: Buy stocks with weekly RSI > 60; exit when weekly RSI < 40,positional,Indian stocks,weekly,Weekly RSI crosses/above 60,Weekly RSI < 40,Weekly RSI < 40,RSI length number not given (14 assumed),Weekly OHLC,yes,none,high
Packet_2026-12-06_03,CmCaUILm9U0,"Trading Mistakes Explained | FOMO, Journal, Stop-Loss & Position Sizing | Vishal Malkan","R2: Quantity = fixed rupee risk per trade / (entry - stop); trade cash, not futures, when the lot size breaks the risk limit",other,Indian stocks,any,n/a,Setup stop,n/a,"Example risk Rs 10,000",Prices,yes,none,high
Packet_2026-12-06_03,CmCaUILm9U0,"Trading Mistakes Explained | FOMO, Journal, Stop-Loss & Position Sizing | Vishal Malkan","R3: Positional (10-50% target) entries may be taken up to 1-2 days late; if price has moved far from the stop, cut quantity to keep rupee risk constant or skip",positional,Indian stocks,weeks-months,Late entry allowed 1-2 days,Original stop,Target 10-50%,Target >= 10%,Daily OHLC,partly,none,medium
Packet_2026-12-06_03,CmCaUILm9U0,"Trading Mistakes Explained | FOMO, Journal, Stop-Loss & Position Sizing | Vishal Malkan","R4: After 2 consecutive stop-outs in the same stock, re-enter a 3rd time only for top-rated setups",positional,Indian stocks,weeks,3rd entry only on strong setup,Same,Same,Rating scale number not given,Trade log,partly,Winner covers two losses,low
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,"R1: Fade public stock tips: 5-10 min after a recommendation, take the opposite side with a 1.5-2% stop",intraday,NSE stocks,intraday,"5-10 min after tip, reverse direction",1.5-2%,number not given,Public tip time known,Tip timestamps + 1-min data,partly,~90% of tips reverse,medium
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,R2: Breakout retest: after a resistance break do nothing; buy the first return to the broken level (and mirror for breakdowns: short the retest),swing,NSE stocks,intraday/swing,Retest of broken level,number not given,number not given,Prior level touched repeatedly,OHLC,yes,"80% of breakouts fail, 20% succeed",medium
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,R3: Gap-up stock that trades back below previous-day high after 9:30 -> short; gap-down stock that trades back above previous-day low after 9:30 -> long,intraday,NSE F&O stocks,5 min,Cross of PDH/PDL after 9:30,1.5-2%,Trail 13-period 5-min MA,Prior 2-3 day move 2-3% (unclear),Daily + 5-min OHLC,yes,none,medium
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,"R4: OI-gainer momentum: from top 5 gainers/losers pick the stock with OI +7% at 9:30 (or +4% by 9:40), wait 5 min, trade in its direction; stop 1.5-2%; trail 13-period 5-min MA (1 close below) or 8-period (2 closes below)",intraday,NSE F&O stocks,5 min,5 min after selection,1.5-2%,MA trail as described,Skip if already ran 2-3 days (long) or fell 3-4 days (short),"Intraday OI change, 5-min OHLC",yes,none,medium
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,"R5: Short-covering long: at 9:20-9:30, among short-covering stocks pick those that fell 5-6 days in a row; buy when they make a new day high",intraday,NSE F&O stocks,5 min,New day high,1.5-2%,MA trail,5-6 consecutive down days,"OI + price (short-covering build-up), daily OHLC",yes,none,medium
Packet_2026-12-06_03,DHaS5cGg42E,Aaj Trading Loss ka dar khatam ho jayega | @Way2Laabh | Share Market | Josh Talks Hindi,R6: Flat open (gap within ~0.25-0.35%): no trade in first 15 minutes,intraday,Nifty/stocks,15 min,After 9:30,n/a,n/a,Gap size,Gap data,yes,none,low
Packet_2026-12-06_03,DtCvbAPZBGA,The Impossible Trades - Perfect Trading Strategy,"R1: Mark prior weekly candle lows/highs as reversal zones; at the zone on 15-min wait for a strong reversal candle, then enter on any trigger (9/10 EMA, BB, breakout); allow re-entry after 1-3 stop-hunts",swing,"Bitcoin, Nifty, any",weekly zone + 15 min,Strong reversal candle then trigger,Beyond zone extreme (number not given),Big target (number not given); trail,Price at weekly level,Weekly + 15-min OHLC,partly,"~1:2.5 R:R; ~6,700 pts on Bitcoin",low
Packet_2026-12-06_03,DtCvbAPZBGA,The Impossible Trades - Perfect Trading Strategy,"R2: If price repeatedly fails to break the previous high, expect a break of the low 1-3 times, then a reversal up (fade the breakdown)",swing,Any,15 min,After the 1st-3rd low break fails,number not given,number not given,Lower high structure,15-min OHLC,partly,none,low
Packet_2026-12-06_03,Eg8IyTPoaQY,Iron Condor Options Trading Strategy - Best Explanation,"R1: Iron condor: sell call and put each at ~13% probability ITM (approx. delta 0.13), buy wings 5 points further OTM, 30-60 DTE, same probability on both sides",options,US stocks/ETFs; adaptable to Nifty,30-60 DTE,Single 4-leg order for net credit,Max loss = width - credit,Close near zero (e.g. 0.01) or expire,Neutral view,"Option chain with POP/delta, IV",yes,High probability of profit,high
Packet_2026-12-06_03,Eg8IyTPoaQY,Iron Condor Options Trading Strategy - Best Explanation,R2: Risk math: max loss = wing width - credit; breakevens = short call + credit and short put - credit; size by max loss,options,Any,n/a,n/a,Width - credit,n/a,n/a,Premiums,yes,none,high
Packet_2026-12-06_03,Eg8IyTPoaQY,Iron Condor Options Trading Strategy - Best Explanation,R3: Strike distance trade-off: far strikes give ~1:4 reward:risk (101 vs 399); moving shorts 10 points closer raised credit to 170 - test which distance maximises expectancy,options,Any,30-60 DTE,Compare strike distances,Width - credit,Expiry/early close,n/a,Historical option chains,yes,none,medium
Packet_2026-12-06_03,HiEXxwlbLqQ,(title not given),"R1: Ratio backspread: at ~9:16 buy 2 lots ATM option and sell 1 lot ITM option of the same type whose premium is ~2x ATM (net near zero); calls for up view, puts for down view",options,BankNifty/Nifty,"intraday, 4+ DTE",9:16 AM,2% of margin,5% profit or 10:30 if direction is against,Direction guess required (50% assumed),"Intraday option prices, margin",yes,Win 5-6% vs loss 2%; positive at 50% hit rate,high
Packet_2026-12-06_03,HiEXxwlbLqQ,(title not given),R2: Expiry selection for backspread: never on expiry day; need >=4-5 days to expiry; if current expiry is within 2-3 days use the next one,options,BankNifty/Nifty,n/a,Choose expiry with >=4-5 DTE,n/a,n/a,DTE,Expiry calendar,yes,Max loss sits at expiry near strikes,high
Packet_2026-12-06_03,HiEXxwlbLqQ,(title not given),"R3: Time stop: if by 10:30 the market is moving against the side of the backspread, close it (approx. 2.9-3% loss seen in example)",options,BankNifty/Nifty,intraday,n/a,10:30 time check,10:30,Opposite direction at 10:30,1-min option data,yes,none,medium
Packet_2026-12-06_03,MoH0YNCtClI,Top 4 BESS Stocks in India | Battery Energy Storage Stocks | 2026 Analysis,R1: Theme screen: BESS value-chain companies with PE <= ~12 and guided growth >= 30-40% (PEG < 0.5) = accumulate,investing,Indian small/midcaps,1-3 years,Accumulate on valuation + guidance,number not given,Track guidance delivery (number not given),Management guidance credibility,"Financials, guidance, order books",partly,PE 11-12.5 with 30-40% growth is cheap,medium
Packet_2026-12-06_03,MoH0YNCtClI,Top 4 BESS Stocks in India | Battery Energy Storage Stocks | 2026 Analysis,"R2: Track management BESS capacity and revenue guidance quarterly (e.g. 2.5 GW plant, Rs 775 cr -> Rs 1,100 cr, FY28 Rs 1,500 cr BESS); exit if guidance is missed",investing,BESS stocks,quarterly,n/a,Guidance miss,number not given,Execution,"Quarterly results, concalls",partly,"Revenue 3-4x, PAT 3x in 2-2.5 yrs",medium
Packet_2026-12-06_03,R7J8worMZS8,NIFTY & BANK NIFTY ANALYSIS FOR TOMORROW | FRIDAY MARKET | 4 DECEMBER 2026,"R1: On a flat open, trade in the direction the prior range breaks; treat a 3rd test of resistance as important",intraday,Nifty,intraday,Range break after flat open,number not given,number not given,Flat open; range number not given,Nifty 5-min,partly,none,low
Packet_2026-12-06_03,Sb3r2XHrKzg,Nifty Prediction & Sensex Analysis for Tomorrow & market news | 4th December 2026 | RBI POLICY p2,R1: RBI policy day: expect a move opposite to the eventual direction 15-25 min after the repo announcement; trade the reversal after that spike,options,Nifty weekly options,intraday,After 10:15-10:25 counter-spike fails,number not given,2x-5x premium,Scheduled RBI announcement,"RBI dates, Nifty 1-min",yes,Opposite-side spike happens 'every time',medium
Packet_2026-12-06_03,Sb3r2XHrKzg,Nifty Prediction & Sensex Analysis for Tomorrow & market news | 4th December 2026 | RBI POLICY p2,"R2: Event day: buy far-OTM CE/PE costing ~Rs 15-60; on gap-up buy CE pullback that holds above the opening reference premium (e.g. 26,000 CE at 62); on gap-down use PE (e.g. 25,300 PE at 44)",options,Nifty weekly options,intraday,"Pullback holding above reference premium, then continuation",Premium below reference (62/44),2x-5x premium,Gap direction decides CE vs PE,Option 1-min premiums,yes,40-50 -> 450; 30 -> 230,medium
Packet_2026-12-06_03,Sb3r2XHrKzg,Nifty Prediction & Sensex Analysis for Tomorrow & market news | 4th December 2026 | RBI POLICY p2,"R3: Breakdown-failure entry: if the premium first breaks below its reference and then recovers above it, trade the reversal",options,Nifty weekly options,intraday,Recovery above reference after breakdown,Fresh low,number not given,Event day,Option 1-min premiums,yes,none,medium
```

ALL VIDEOS DONE: 20