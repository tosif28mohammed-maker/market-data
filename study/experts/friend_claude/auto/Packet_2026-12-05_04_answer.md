# Packet_2026-12-05_04 - Answer (19 videos)

Format of each rule in section B:
Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity

---

### Video 1: Best EMA + VWAP Strategy | Best Intraday Trading Strategy for NIFTY & BANKNIFTY | Trader CA Mohit | 900g8oVHg_Y
Useful: YES

**A. Key points**
1. Chart: 1-minute timeframe, used for option buying on Nifty / BankNifty.
2. VWAP source set to HLC/3 (high+low+close)/3, not OHLC/4 or HL/2.
3. Two EMAs: 9 EMA (green) and 21 EMA (red). Speaker says "9 MA" once and "9 EMA" later; treat as EMA.
4. CALL entry needs 3 conditions on the same candle: (a) price above VWAP, (b) 9 EMA >= 21 EMA, (c) entry candle is a strong green "engulfing" candle that closes ABOVE THE HIGH of the previous red candle.
5. PUT entry is the mirror: price below VWAP, 9 EMA below 21 EMA, strong red candle closing below the LOW of the previous green candle.
6. Stop-loss: below the entry candle low (call) / above entry candle high (put).
7. Target: 1:3 risk-reward.
8. Filter: never buy a put while price is above VWAP; puts only when price is below VWAP (and vice versa for calls).
9. Claimed accuracy: 60%+.

**B. Rules**
- **R1.1** Rule: Buy CALL when price > VWAP(HLC3), 9 EMA >= 21 EMA, and a strong green candle closes above the prior red candle's high | Type: intraday options | Market: Nifty, BankNifty index options (strike number not given) | Timeframe: 1-min | Entry: close of the engulfing candle | Stop: low of entry candle | Exit: target = 3x risk (1:3) | Conditions: all 3 on same/consecutive candle; "strong" candle not quantified | Data needed: 1-min index OHLCV, VWAP, 9/21 EMA, option prices | Testable: yes | Claim: 60%+ accuracy | Clarity: high
- **R1.2** Rule: Buy PUT, mirror of R1.1 (price < VWAP, 9 EMA < 21 EMA, strong red candle closes below prior green candle's low) | Type: intraday options | Market: Nifty, BankNifty | Timeframe: 1-min | Entry: close of the red engulfing candle | Stop: high of entry candle | Exit: 1:3 | Conditions: never take a put above VWAP | Data needed: same as R1.1 | Testable: yes | Claim: 60%+ accuracy | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Their "engulfing" is non-standard (close beyond prior candle's high/low, body size ignored), which is actually easier to code. Stop is on the underlying candle but the trade is in options, so the 1:3 needs to be defined on spot or premium; not stated. 60% win rate at 1:3 on 1-min charts is a very strong claim, costs/slippage will eat a lot.

---

### Video 2: Gold Is Crashing. Central Banks Are Buying It Anyway | Stanley Druckenmiller | Macro Tradecraft | 99WmwCaaaYc
Useful: PARTLY

**A. Key points**
1. Central bank gold buying in the latest quarter up 42% YoY, strongest quarter since end 2024 (claim).
2. Year-to-date central bank buying 6% above same stretch last year (claim).
3. Gold fell nearly 7% in the month, ending below $4,000/oz.
4. Something "slipped about half a percentage point to roughly 7.9%" (metric not clear in transcript; possibly a share of reserves or ETF metric, transcript may be wrong).
5. Core logic: when the 10Y US Treasury yields 5%, gold has an opportunity cost; hedge funds sell gold, central banks keep buying ("gold drops 30% and you buy a little more").
6. 10Y real yield rose from ~2.63% to ~2.86% between Nov 6 and Nov 12; when the 10Y nominal jumped back above 5%, gold fell ~3% in one day.
7. Gold ~27-30% below its January peak (~$5,300).
8. Retail bar/coin demand -19% YoY to 268 tonnes.
9. Large speculators net long ~104,000 futures contracts (early Nov), near their 20-year average, i.e. not capitulation.
10. Bull setup would be when yield pressure and central bank support point the same way (yields falling).

**B. Rules**
- **R2.1** Rule: Gold is pressured when US 10Y nominal yield > 5% and/or 10Y real yield rising; expect negative daily gold returns on days 10Y crosses above 5% | Type: macro | Market: Gold (COMEX / MCX gold) | Timeframe: daily | Entry: number not given (implied: avoid/short gold while 10Y > 5% and real yield rising) | Stop: number not given | Exit: number not given (implied: when yields fall) | Conditions: 10Y > 5%, real yield up | Data needed: daily gold price, US10Y nominal, 10Y TIPS yield | Testable: yes | Claim: gold -3% on the day 10Y went back above 5% | Clarity: medium
- **R2.2** Rule: Positioning filter: speculator net long near 20-year average = no washout yet; a real bottom signal would be spec positioning far below average | Type: macro | Market: Gold futures | Timeframe: weekly (COT) | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: COT net long vs 20Y average | Data needed: CFTC COT data | Testable: partly | Claim: 104,000 contracts ~ 20Y avg | Clarity: low
- **R2.3** Rule: Bullish regime for gold = yields falling while central bank buying stays strong (both forces same direction) | Type: macro | Market: Gold | Timeframe: monthly/quarterly | Entry: when 10Y starts falling (level not given) | Stop: number not given | Exit: number not given | Conditions: CB buying up YoY | Data needed: WGC central bank demand, US10Y | Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track:** No dated price forecast. Track: does gold recover when US10Y falls below 5% (dated from Nov 2026 context).

**D. Comment:** Title uses Druckenmiller's name but content reads like a narrated macro explainer; attribution to him is unverified. The yield-vs-gold opportunity-cost logic is sound and testable, but gold has ignored real yields for long stretches since 2022, so test regime stability.

---

### Video 3: (title not given) | (channel not given) | 9LNiDc1KTH8
Useful: YES

**A. Key points**
1. VWAP = volume weighted average price, daily fair value; better than a plain MA because volume is included.
2. Avoid buying when price is too far above VWAP; avoid selling when too far below.
3. Claim: 66% of price action within 1 SD VWAP band, 95% within 2 SD (normal distribution claim).
4. Trend: price above VWAP + VWAP sloping up = uptrend; below + sloping down = downtrend.
5. VWAP acts as support (price above) / resistance (price below); bands strongest when they coincide with S/R.
6. Setup 1 (trend + confluence), 5-min chart: price breaks VWAP early but within first 4-6 candles returns to the other side and holds; previous-day S/R near VWAP = confluence; enter on strong candle (big red close below VWAP at resistance, or bullish hammer at support); SL above candle high / below recent swing low; target 2:1.
7. Setup 2 (mean reversion to VWAP): skip first hour (high volume/volatility); sell near upper band, buy near lower band, target = VWAP; entry only on candle with large body and close near its extreme; SL above candle high or above resistance level.
8. Invalid candles: small bodies, close in the middle, or small relative to prior candles.

**B. Rules**
- **R3.1** Rule: VWAP + prior-day S/R confluence; after open, price reclaims/loses VWAP within first 4-6 candles; trade a strong rejection candle at the confluence | Type: intraday | Market: stocks/index (any liquid) | Timeframe: 5-min | Entry: close of strong red candle closing below VWAP at resistance (short) or bullish hammer at support near VWAP (long) | Stop: above signal candle high (short) / below recent swing low (long) | Exit: 2R target | Conditions: VWAP within touching distance of prior day S/R; "first 4-6 candles" rule | Data needed: 5-min OHLCV, VWAP, prior day H/L levels | Testable: yes | Claim: none | Clarity: medium
- **R3.2** Rule: VWAP band mean reversion: after first hour, fade moves at upper/lower band with a strong reversal candle, target VWAP | Type: intraday | Market: any liquid | Timeframe: 5-min | Entry: close of large-body candle closing near its extreme, at band (band multiplier number not given, 1 or 2 SD) | Stop: above signal candle high / above resistance (short), below candle low (long) | Exit: VWAP | Conditions: not in first hour; best when band = S/R | Data needed: 5-min OHLCV, VWAP + SD bands | Testable: yes | Claim: 66% within 1SD, 95% within 2SD | Clarity: medium
- **R3.3** Rule: Filter: no new longs when price is "too far" above VWAP, no shorts too far below | Type: intraday | Market: any | Timeframe: intraday | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: "too far" not quantified (number not given) | Data needed: VWAP, bands | Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Clean, codable setups. The 66%/95% band claim assumes normal returns; intraday returns are fat-tailed (and 1 SD is 68%, not 66%). Setups 1 and 2 conflict on trend vs fade, so a regime filter (VWAP slope) is needed to choose.

---

### Video 4: Intraday Trading Kaise Kare? Trading Step by Step for Beginners in Hindi | Pushkar Raj Thakur | ACT6tilM0to
Useful: NO (beginner basics on order placing plus crypto exchange promotion; only numbers are leverage arithmetic and generic 1:2 RR).

---

### Video 5: How I Generate Monthly Income With Credit Spreads (Full Free System) | Credit Spread Investing | BvmDe9DHSbA
Useful: YES

**A. Key points**
1. Credit spread = sell one option, buy a further OTM option, same stock, same expiry; limited profit and loss.
2. Put credit spread = bullish/neutral; call credit spread = bearish/neutral.
3. Sell the strike closer to money, buy the farther one (long leg = protection).
4. Max loss = (width x 100) - credit; example 515/520 call spread: ~$190 credit.
5. 5 credit spreads vs 1 naked 200 put on AMD: max loss $1,350 vs $2,492 when stock went to $163.
6. Theta decay curve steepens 30-40 (or 30-45) days before expiry; sell ~30 DTE.
7. Two 29-DTE spreads ($230 total) beat one 71-DTE spread ($167) in credit collected.
8. Strike choice for beginners: POP (probability of profit) 70-80%; speaker says "delta = POP" (see comment).
9. Example: MSFT 420/415 put spread POP 60%, moving strikes lower: POP 69% credit $130 -> $115, then POP 76% credit $76; ~76% POP gives ~$93 on 5-point width.
10. Rule of thumb: ~$100 credit on $5 wide = 25% return on risk ($100/$400) in ~23 days if stock stays above short strike.
11. Width discussion cut off ("~18%", max loss "104..."), numbers incomplete.

**B. Rules**
- **R5.1** Rule: Sell put credit spreads ~30 DTE (range 30-45), short strike at 70-80% POP (short delta ~0.20-0.30), 5-point width | Type: options | Market: US single stocks (MSFT, TSLA, AMD); adaptable to Nifty/BankNifty monthly | Timeframe: positional (~30 days) | Entry: open at ~30 DTE | Stop: number not given (max loss = width - credit) | Exit: hold to expiry for max profit; early profit-take number not given | Conditions: bullish/neutral view | Data needed: option chain with delta/POP, IV, historical option prices | Testable: yes | Claim: ~25% return on risk per ~23 days at ~76% POP; one trade 36% in a month | Clarity: high
- **R5.2** Rule: Call credit spread, mirror of R5.1 above the price | Type: options | Market: US stocks / index | Timeframe: ~30 DTE | Entry: short strike above price at 70-80% POP | Stop: number not given | Exit: expiry | Conditions: bearish/neutral | Data needed: option chain | Testable: yes | Claim: none extra | Clarity: high
- **R5.3** Rule: Prefer two ~30 DTE spreads in sequence over one ~70 DTE spread (more total credit due to faster theta) | Type: options | Market: any | Timeframe: 30 vs 70 DTE | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: same strikes/width | Data needed: historical option prices by DTE | Testable: yes | Claim: $230 vs $167 example | Clarity: high
- **R5.4** Rule: Use spreads instead of naked puts; size several spreads to match one naked put's credit, keeping tail loss capped | Type: options | Market: any | Timeframe: n/a | Entry: n/a | Stop: width-capped | Exit: n/a | Conditions: none | Data needed: option chain | Testable: yes | Claim: $1,350 vs $2,492 loss on AMD | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Error: POP is roughly 1 minus |short delta|, so "70-80% delta" should read short delta 0.20-0.30. Also 1 SD covers ~68%, not 70-80%. 25% return on risk with 76% POP is close to break-even expectancy before costs (0.76x100 - 0.24x400 = -20 if max loss always hit), so exit/stop management decides everything and it was not given.

---

### Video 6: OPTION CHAIN Ka Hidden Formula | Market Ka Agla Move Pakdo | TanishaGarg101 | Tanisha Garg | EITmOSIhzn4
Useful: PARTLY

**A. Key points**
1. Open interest (OI) = count of open contracts; a buyer + seller create 1 contract; squaring off reduces OI.
2. Use NSE option chain, select the current (nearest) expiry.
3. Treats call-side OI as call writers (bearish bets) and put-side OI as put writers (bullish bets).
4. Big OI at far OTM strikes because writers sell OTM (decays fastest).
5. Highest call OI strikes = resistance; example 1st resistance 23,800, 2nd 24,000.
6. Highest put OI strikes = support/buying zones; example 23,500 (highest) and 23,400.
7. Total put OI > total call OI = bullish read (example: put writing ~3,078,562 larger than call writing).
8. Option selling needs at least ~₹1.5 lakh capital.

**B. Rules**
- **R6.1** Rule: Next-day resistance = strikes with largest call OI (1st, 2nd); support = strikes with largest put OI (1st, 2nd), current expiry | Type: intraday | Market: Nifty | Timeframe: daily (prepare EOD, use next day) | Entry: buy near the top put-OI strike in a bullish market (e.g. 23,500 / 23,400) | Stop: number not given | Exit: number not given (implied: call-OI resistance) | Conditions: levels valid only "if OI numbers are maintained"; bias from R6.2 | Data needed: EOD option chain OI per strike, intraday spot | Testable: yes | Claim: none | Clarity: medium
- **R6.2** Rule: Bias: total put OI > total call OI (near ATM range) = bullish; reverse = bearish | Type: intraday/swing | Market: Nifty | Timeframe: daily | Entry: n/a (bias filter) | Stop: n/a | Exit: n/a | Conditions: current expiry | Data needed: option chain OI sums (PCR) | Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track:** none dated (example levels from an old expiry).

**D. Comment:** Standard max-OI support/resistance method, nothing new. Weakness: OI does not tell you who is the aggressor; assuming all OI is writer positioning is a simplification. Daily OI shifts a lot intraday, so EOD levels can be stale by 10 AM.

---

### Video 7: (title not given) | The Option School, Pradeep Singla (from transcript) | ELDQpuP65Wo
Useful: YES

**A. Key points**
1. Structure (monthly Nifty, bearish-hedged put ratio spread): BUY 1 lot 23,600 PE at -25 delta (₹172); SELL 23,200 PE, 400 points lower (₹103.8); SELL 22,800 PE (₹62.5) to finance the rest. Net debit ~₹5-6 (near zero cost).
2. Variation: move the second short from 22,800 to 22,700, giving 100 more points downside room.
3. Estimated margin ~₹44-45k per set; with ₹8 lakh capital he runs 4 lots.
4. Lower breakeven 22,247; optional hedge: buy a weekly put near that breakeven ("full insurance"). He skips it to avoid over-trading freed margin.
5. Profit taking: book half when profit reaches 1.5-2% of capital.
6. Adjustment trigger: if Nifty reaches 22,800 (the lower short strike), take action on the lower put (action not specified).
7. If market rises and ~50% of time has passed, square off the long 23,600 put (transcript says squared off "at 302", transcript may be wrong).
8. Close leftover short put when its premium is ~₹5.
9. Near expiry, gamma risk of big moves; reducing legs cuts margin.
10. Result claim ~3.5-3.6% on ~₹5 lakh deployed; dates in example: 21 May in trade, expiry 26 May.

**B. Rules**
- **R7.1** Rule: Monthly put ratio (1x2 broken): buy ~25-delta PE, sell PE 400 pts below, sell another PE 400 pts further (or 500) to make net cost ~0 | Type: options | Market: Nifty monthly options | Timeframe: positional (monthly expiry) | Entry: buy 25-delta put; shorts at -400 and -800 (or -900) points from long strike | Stop: adjust if spot hits lower short strike (22,800 in example); lower breakeven ~22,247 | Exit: book half at 1.5-2% of capital; close short leg at ~₹5; close long put after ~50% time if market rises | Conditions: margin ~₹45k/set; optional far weekly put hedge near lower breakeven | Data needed: Nifty monthly option chain history with delta, margin calc | Testable: yes | Claim: ~3.5-3.7% per month; 1% within days | Clarity: high
- **R7.2** Rule: Exit cheap short legs when premium <= ₹5 to free margin and remove tail risk | Type: options | Market: Nifty | Timeframe: any | Entry: n/a | Stop: n/a | Exit: premium <= ₹5 | Conditions: none | Data needed: option prices | Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** A concrete, testable monthly ratio structure. Weakness: "100% safe" with a weekly put is false; the weekly expires before the monthly and gap risk returns after it. The naked extra short put means a crash below ~22,250 is open loss, and "take action" at 22,800 is undefined.

---

### Video 8: Gold Prices: Why I Believe They're Going Much Higher | ClearValue Tax | FNJbma4DcR4
Useful: PARTLY

**A. Key points**
1. Gold ~30% below all-time high; speaker treats it as a buying opportunity ("at least 30% discount").
2. Central bank buying +42% vs same quarter last year (same stat as Video 2).
3. Gold drops when leveraged investors get margin calls elsewhere and sell gold for cash; another wave of margin calls could cause another forced-selling round.
4. Gold as inflation hedge: real return matters (gain 3% with 3% inflation = 0 real).
5. Claims 99% probability gold goes up long term (no time frame).

**B. Rules**
- **R8.1** Rule: Accumulate gold after ~30% drawdown from ATH while central bank buying rises YoY | Type: investing | Market: Gold (ETF/physical/SGB) | Timeframe: long term | Entry: drawdown ~30% from ATH | Stop: number not given | Exit: number not given | Conditions: CB buying up YoY | Data needed: gold price history, WGC data | Testable: yes (historic 30% drawdowns, forward returns) | Claim: 99% long-term up | Clarity: medium
- **R8.2** Rule: Expect gold dips during broad risk-asset margin-call episodes (forced selling), then recovery | Type: macro | Market: Gold | Timeframe: days-weeks | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: equity crash/margin call event | Data needed: gold vs equity drawdown days | Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track:** Gold "much higher" long term (no target, no date).

**D. Comment:** Narrative only. Historical test worth doing: gold after 2013 fell ~45% peak-to-trough and took years to recover, so "30% off = buy" has a notable counterexample.

---

### Video 9: Before Buying Any Stock, Check This NSE Data First | CIVIL BEINGS | GJS6JUwWnYk
Useful: YES

**A. Key points**
1. Check NSE "% Deliverable / Traded Quantity" for the stock.
2. Above 60% = stable stock; people are taking delivery (example HDFC Bank 61.38%).
3. Low value = short-term traders (example "Karaaro/Carraro India" 38.59%, transcript may be wrong on name), after a ~27-28% one-month run.
4. One day is not enough: track 3-4 days. Persistently >60% = accumulation into demat; persistently below 40% or 35% = trading interest, may not suit long-term holding.

**B. Rules**
- **R9.1** Rule: Long-term buy filter: delivery % > 60% for 3-4 consecutive days | Type: investing/swing | Market: NSE cash stocks | Timeframe: daily | Entry: after 3-4 days > 60% (price trigger not given) | Stop: number not given | Exit: number not given | Conditions: delivery % persistent | Data needed: NSE bhavcopy with delivery data | Testable: yes | Claim: none | Clarity: high
- **R9.2** Rule: Avoid for long-term holding when delivery % stays below 35-40% for several days (speculative momentum) | Type: investing | Market: NSE cash | Timeframe: daily | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: "many days" not quantified | Data needed: bhavcopy delivery | Testable: yes | Claim: such stocks may give lower long-term return | Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** Easy to backtest with bhavcopy. Weakness: delivery % is structurally high for large caps and low for high-volume midcaps, and it says nothing about direction (delivery-based selling also counts), so compare vs the stock's own average, not a fixed 60%.

---

### Video 10: Simple & Powerful Options Selling Strategy | Gap Up & Gap Down ki No Tension | Nifty Learning with Brijesh | HPX_7PfjFe8
Useful: YES

**A. Key points**
1. Pure intraday option selling, so no overnight gap risk.
2. Trading window 9:20 AM to 3:00 PM; first 5-min candle must close; all positions squared off by 3:00 PM; no new trade after 3:00.
3. Max 3-4 trades per day.
4. Timeframe 5-min (can customize to 1, 3, 15).
5. Indicators: 34-period EMA (speaker says "34 days", meaning 34 periods) + RSI(14) with both overbought/oversold lines at 50.
6. Sell ATM options, weekly expiry, Nifty or Sensex.
7. Sell PUT entry: a candle that forms fully above the 34 EMA (not touching it) with RSI > 50; enter at that candle's close.
8. Exit: first of (a) a candle closes below the 34 EMA, (b) RSI falls below 50, (c) 3:00 PM.
9. Sell CALL is the mirror (implied).
10. Practice 1 lot for 3-6 months or backtest first.

**B. Rules**
- **R10.1** Rule: Sell ATM weekly PE when a 5-min candle is entirely above 34 EMA and RSI(14) > 50 | Type: options (intraday selling) | Market: Nifty, Sensex weekly options | Timeframe: 5-min | Entry: close of first candle fully above EMA with RSI > 50, between 9:20 and 15:00 | Stop: candle close below 34 EMA or RSI < 50 (whichever first) | Exit: same as stop, or 15:00 hard exit | Conditions: max 3-4 trades/day | Data needed: 5-min index OHLC, ATM option prices | Testable: yes | Claim: theta + delta both work in favor | Clarity: high
- **R10.2** Rule: Sell ATM weekly CE, mirror: candle fully below 34 EMA and RSI < 50 | Type: options | Market: Nifty, Sensex | Timeframe: 5-min | Entry: candle close fully below EMA with RSI < 50 | Stop: close above EMA or RSI > 50 | Exit: same / 15:00 | Conditions: max 3-4 trades | Data needed: same | Testable: yes | Claim: none | Clarity: medium (mirror implied, not shown)

**C. Forecasts to track:** none.

**D. Comment:** Fully mechanical, good algo candidate. Weakness: exit only on EMA/RSI flip means no hard premium stop; a sharp spike against an ATM short can cost a lot inside one 5-min candle. Test on Sensex vs Nifty separately.

---

### Video 11: Central Banks Are Buying Gold... So Why Is It Falling? | Why X | HndaLYywJn4
Useful: PARTLY

**A. Key points**
1. Fed hiked on Sept 16 (first hike since 2023), range to 3.75-4.00%, vote 12-0; chair Kevin Warsh.
2. As of Oct 20, CME FedWatch ~94% odds of a hike "that day" (Dec meeting); ~83% odds of hold at Oct 27-28 meeting.
3. 10Y TIPS real yield 2.84% (Oct 14); Sept 17 auction 2.65%, highest since Oct 2008.
4. Sept CPI 3.7% YoY (0.1 above estimates); PPI +1.3% MoM (biggest since Mar 2022), 6.3% YoY; ex food & energy only 2.6%.
5. Gold that week: low ~$4,073 (Wed), high ~$4,217 (Mon), close $4,165 (Fri), down ~0.5% for week.
6. US 10Y nominal hit 5.349%, highest since April 2002.
7. Jan 30: Warsh nominated; gold -9% to ~$4,895, NY futures -11%+, biggest gold fund -9% on record volume (leveraged selling).
8. Gold end Aug ~$4,449, end Sept ~$4,157 (~-7%); jewellery sales by weight ~-15% last year.
9. Bear case for gold: inflation stays high, Fed hikes on Dec 9 and signals more, TIPS keep paying ~3% real.
10. StoneX (D. Pavalonis, Oct 16): if 10Y falls below 5% that is quite positive for gold; speaker also watches 10Y < 5%.

**B. Rules**
- **R11.1** Rule: Gold bullish trigger: US 10Y nominal closes below 5% | Type: macro | Market: Gold | Timeframe: daily/weekly | Entry: buy gold when 10Y < 5% | Stop: number not given | Exit: number not given | Conditions: Fed not signalling more hikes | Data needed: US10Y daily, gold | Testable: yes | Claim: "quite positive" for gold (StoneX) | Clarity: medium
- **R11.2** Rule: Opportunity-cost filter: TIPS real yield ~3% (2.65-2.84%) = headwind for gold; falling real yield = tailwind | Type: macro | Market: Gold | Timeframe: weekly | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: real yield trend | Data needed: 10Y TIPS yield | Testable: yes | Claim: none | Clarity: medium
- **R11.3** Rule: Event risk: Fed chair nomination / hawkish surprise causes leveraged gold liquidation (-9% day) | Type: macro | Market: Gold, gold ETFs | Timeframe: daily | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: leveraged positioning high | Data needed: gold daily, ETF volume | Testable: partly | Claim: -9% spot, -11% futures on Jan 30 | Clarity: low

**C. Forecasts to track:**
- FOMC Dec 9, 2026: hike expected (market odds ~94% as of Oct 20 per video). Track outcome.
- Gold reaction if US10Y falls below 5% (open date).

**D. Comment:** Data-heavy, well-sourced macro context, few trading rules. Good piece: it separates headline vs core inflation (2.6% core), meaning energy drove the print, which weakens the "more hikes" case. All figures are 2026 events; verify against FRED/CME before using.

---

### Video 12: 9.45 se pehle Entry mat lena | 30 MIN OPTION TRADING STRATEGY | DEEPAK WADHWA | The Millionaires Mind | IKn_wIuQFMc
Useful: YES

**A. Key points**
1. Mark high and low of the first 30-min candle (9:15-9:45). No entry before 9:45.
2. If the high breaks: sell ATM (or slightly ITM) PUT. If the low breaks: sell CALL.
3. Target: only 30 points of premium.
4. Stop: 40-50 points, OR when the opposite side of the first candle (its low for a put sale) breaks; a fixed 50-point SL is also acceptable.
5. Admits RR below 1; relies on high hit rate.
6. Example: a 378-point index candle means ATM option moved ~150 points, so 30 is easy.
7. Mini backtest: 3 days, 2 profit, 1 loss; flat days produce losses.

**B. Rules**
- **R12.1** Rule: 30-min opening range breakout, option selling: high break -> sell ATM PE, low break -> sell ATM CE | Type: options (intraday) | Market: BankNifty/Nifty (index implied BankNifty by point sizes; not explicitly named) | Timeframe: 30-min range, intraday | Entry: break of 9:15-9:45 high/low (close vs touch not specified here) | Stop: 40-50 premium points or opposite side of first 30-min candle | Exit: +30 premium points (trail optional) | Conditions: no entry before 9:45 | Data needed: 1/3-min index OHLC, ATM option prices | Testable: yes | Claim: "30 points daily", high probability; 2 of 3 wins | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Same system as Video 15 (more detail there). Breakeven win rate with 30 target vs 50 stop is 62.5% before costs; a 3-day backtest proves nothing. Needs a 2-3 year test on BankNifty, which is easy.

---

### Video 13: Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street | Audio books | IbfTo61DCvw
Useful: YES

**A. Key points**
1. Six stock categories with growth bands: slow growers 2-4% (avoid mostly), stalwarts 10-12% EPS growth, fast growers 20-25%/yr, plus cyclicals, turnarounds, asset plays.
2. Ideal: moderately fast growers (20-25%) in a non-growth industry, with a niche.
3. Avoid companies selling 25-50% of output to a single customer.
4. Avoid excessively high P/E (P/E 40 = 40 years payback); compare P/E to the company's own history and peers; low P/E for slow growers, high for fast.
5. Example ideal: 50% growth at P/E 10 (La Quinta), institutional ownership below 20% = positive.
6. Debt check: long-term debt falling, cash rising; overvalued assets + high debt is dangerous (e.g. $400M assets vs $300M debt).
7. Stalwarts: think of selling after ~50% gain in 1-2 years; slow growers: sell after 30-50% gain or fundamentals deteriorate.
8. Stalwart sell signs: P/E 15 vs peers 11-12, new products mixed, growth slowing.
9. Fast grower sell signs: P/E > 30 while best growth projection is 15-20% for next 2 years; sales -3% last quarter; top 2 execs leave; 40 analysts top-rated + 60% institutional + 3 magazine covers = sell.
10. Cyclicals bought at wrong point of cycle can lose 50%+.
11. Do not use 10% stop-loss orders; "down 25%, I'm a buyer" if story intact.
12. Return goal 12-15%/yr after costs vs 9-10% index; avoid options, futures, shorting.
13. Avoid "diworsification" (acquisitions outside core).

**B. Rules**
- **R13.1** Rule: Buy companies growing EPS 20-25% in a slow/no-growth industry, with niche, at P/E not exceeding growth rate | Type: investing | Market: stocks (adapt to NSE) | Timeframe: multi-year | Entry: growth 20-25%, P/E <= growth (PEG <= 1), institutional holding < 20% | Stop: none (reassess story; no 10% stop) | Exit: R13.3 signs | Conditions: low debt, falling LT debt | Data needed: EPS growth, P/E, shareholding pattern, balance sheet | Testable: yes | Claim: target 12-15%/yr after costs | Clarity: high
- **R13.2** Rule: Exclusion screen: customer concentration 25-50% single customer; P/E ~40; overvalued assets with high debt | Type: investing | Market: stocks | Timeframe: long term | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: annual report data | Data needed: segment/customer disclosure, P/E, D/E | Testable: partly | Claim: none | Clarity: medium
- **R13.3** Rule: Sell a fast grower when P/E > 30 and forward growth estimate only 15-20%, or quarterly sales fall 3%, or key execs leave, or consensus euphoria (40 analysts buy, 60% institutional) | Type: investing | Market: stocks | Timeframe: long term | Entry: n/a | Stop: n/a | Exit: any listed sign | Conditions: none | Data needed: P/E, estimates, quarterly sales, ownership | Testable: partly | Claim: none | Clarity: medium
- **R13.4** Rule: Stalwarts (10-12% EPS growth): take profit after ~30-50% gain in 1-2 years; sell if P/E 15 vs peers 11-12 or growth slows | Type: investing | Market: large caps | Timeframe: 1-2 years | Entry: number not given | Stop: none | Exit: +30-50% or relative P/E premium | Conditions: none | Data needed: EPS growth, peer P/E | Testable: yes | Claim: none | Clarity: high
- **R13.5** Rule: No fixed 10% stop-loss on fundamental holdings; add on 25% drop if story intact | Type: investing | Market: stocks | Timeframe: long term | Entry: add at -25% | Stop: none | Exit: story breaks | Conditions: fundamentals unchanged | Data needed: price + fundamentals | Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track:** none (1980s examples).

**D. Comment:** Classic, still useful as a screen; PEG and customer-concentration rules port well to Indian stocks. Weakness: "add at -25%" is survivorship-biased without an objective "story intact" test; costs (4% commissions) are dated.

---

### Video 14: This VWAP + Pivot Strategy Works Every Single Day on Stocks | Lemonn | IdfLK-sLjsA
Useful: PARTLY

**A. Key points**
1. Trade intraday stocks (cash or futures), not options.
2. Fixed watchlist of ~3-4 stocks; experienced traders do this.
3. Pivot = (prev day high + low + close)/3; R1, R2, S1, S2 derived from it; use previous-day data.
4. 5-min chart only (not 1 or 15); always wait for candle close.
5. Targets are not discretionary: next pivot level, previous day close, or S1/R1.
6. If R1 breaks, first target is the next level; if S1 breaks, next level down.
7. VWAP adds volume; exact VWAP entry condition not captured in transcript.

**B. Rules**
- **R14.1** Rule: 5-min close beyond a classic pivot level (R1/S1) with VWAP confirmation; target next pivot level | Type: intraday | Market: NSE stocks (cash/futures) | Timeframe: 5-min | Entry: candle close above R1 (long) / below S1 (short); VWAP condition number not given (likely price on same side of VWAP) | Stop: number not given | Exit: next pivot level, or prev-day close / next level | Conditions: fixed 3-4 stock watchlist | Data needed: daily H/L/C, 5-min OHLCV, VWAP | Testable: yes | Claim: "works every single day" (title) | Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Classic floor pivots, nothing new; filtered transcript lost the VWAP and stop details. "Works every day" is marketing. Worth testing only as part of a pivot-break study.

---

### Video 15: BEST OPTION SELLING STRATEGY FOR INTRADAY | DEEPAK WADHWA | The Millionaires Mind | N_E3A4DGKeg
Useful: YES

**A. Key points**
1. BankNifty; 9:15-9:45 observe only (BTST/STBT positions settle in first half hour; fresh positions build from 9:45).
2. Mark 30-min first candle high and low, then switch to 3-min chart.
3. Entry: 3-min candle CLOSES above the 30-min high -> sell ATM PE (example: high 46,200 -> sell 46,200 PE). Option buyers buy ATM CE instead.
4. Target: 30 premium points (needs ~50 points spot move).
5. If target hit and market keeps going: done for the day.
6. If price reverses and a 3-min candle closes below the 30-min low: sell ATM CE (second trade); the first put often still shows 10-15 points due to theta.
7. Example day: 30 + 30 = 60 points.
8. No volume, no RSI; pure price action; start with 1 lot and scale 2, 5, 10.
9. Claims running it 3-4 years.

**B. Rules**
- **R15.1** Rule: BankNifty 30-min ORB on 3-min close; sell ATM option opposite to breakout direction (high break -> short PE, low break -> short CE) | Type: options (intraday) | Market: BankNifty (now monthly-only expiry; Nifty adaptable) | Timeframe: 30-min range, 3-min trigger | Entry: 3-min close beyond 9:15-9:45 range | Stop: number not given in this video (Video 12: 40-50 pts or opposite range side) | Exit: +30 premium points; stop trading after target | Conditions: max 2 trades (one each side), second only if opposite side breaks | Data needed: 3-min BankNifty OHLC, ATM option prices | Testable: yes | Claim: 30 points daily; profitable 3-4 years | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** More precise than Video 12 (3-min close trigger, reversal second trade). Weakness: on a whipsaw day both shorts can lose; and with BankNifty weekly expiry gone, monthly ATM premiums have less theta early in the month, so 30 points needs bigger spot moves. Test pre and post Nov 2024.

---

### Video 16: Kam paison mein Option Selling kaise karein? Option Selling For Beginners | SAGAR SINHA | Sagar Sinha | OFbl_R4dB6k
Useful: PARTLY

**A. Key points**
1. Claim: SEBI says ~80% of option buyers lose (speaker's figure).
2. Claim: Nifty is sideways ~60-70% of the time, favoring sellers via theta.
3. Brokerage eats ~20% of yearly profit for active option traders.
4. Option selling can start with ₹20-25k (method for that capital not captured).
5. Sell OTM options only (pure time value): uptrend -> sell OTM puts, downtrend -> sell OTM calls (implied mirror).
6. Beginners: sell far OTM; premium hint "5, 6, 7, 8" (likely ₹5-8 premium, transcript may be wrong).
7. Realistic seller expectation ~2% per month on capital, not per day.

**B. Rules**
- **R16.1** Rule: Sell far OTM option in the trend direction (PE in uptrend, CE in downtrend) to harvest theta | Type: options | Market: Nifty/BankNifty | Timeframe: number not given (likely weekly expiry) | Entry: far OTM strike, premium ~₹5-8 (transcript may be wrong) | Stop: number not given | Exit: expiry / decay to zero | Conditions: trend identification method not given | Data needed: option chain history | Testable: partly | Claim: sellers profitable ~70-80% of time; ~2%/month realistic | Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Logic flaw: "80% of buyers lose so 80% of sellers win" ignores costs and that sellers' losses are rare but large; SEBI's own study showed ~9 of 10 F&O traders (buyers and sellers combined) lost. Far-OTM ₹5 premiums give tiny reward vs tail risk. "Sideways 60-70%" is undefined.

---

### Video 17: (title not given) | (channel not given) | OrHZKlzo9ck
Useful: YES

**A. Key points**
1. OI = open contracts; change in OI shows fresh positions vs squaring off.
2. Example Nifty Oct 11 (5-min): price broke 25,000 with strong green candle, above 20-period MA, bullish pattern; then reversed. OI data warned in advance.
3. At 9:15: 25,000 strike had call OI ~39 lakh vs put OI ~46 lakh (put > call by ~7 lakh) -> put writers in control, support.
4. By ~10:10, long-wick doji: put OI +1.89 lakh (total ~65 lakh), call OI +21.97 lakh (total ~61.36 lakh). Total still favors puts, but intraday CHANGE in call OI exceeded put change by ~31,000+ (transcript numbers inconsistent, may be wrong) -> 25,000 becomes resistance.
5. Rule: for intraday scalping, use change in OI since open, not total OI.
6. Entry: when price closes back below 25,000 with bearish price action -> short. Avoids fake breakouts.
7. Price/OI table: price up + OI down = short covering, not sustainable; price up + OI up = long build-up, bullish. (Other two cases cut off; standard: price down + OI up = short build-up; price down + OI down = long unwinding.)
8. Extra rules: after positive results, an OI resistance is more likely to break, so don't short; repeated tests weaken S/R; rely on live change in OI over previous day OI.

**B. Rules**
- **R17.1** Rule: At a key strike, if intraday change in call OI > change in put OI, treat level as resistance; short when price closes back below it with bearish candle | Type: intraday options/futures | Market: Nifty (BankNifty weekly discontinued) | Timeframe: 5-min | Entry: 5-min close back below the strike after a failed breakout | Stop: number not given (likely above breakout high) | Exit: number not given | Conditions: change in call OI > change in put OI since 9:15 at that strike | Data needed: intraday strike-wise OI snapshots, 5-min OHLC | Testable: yes (needs intraday OI history) | Claim: avoids fake breakouts | Clarity: medium
- **R17.2** Rule: Mirror: change in put OI > change in call OI at a strike = support; long on close back above it | Type: intraday | Market: Nifty | Timeframe: 5-min | Entry: close back above strike | Stop: number not given | Exit: number not given | Conditions: as above | Data needed: same | Testable: yes | Claim: none | Clarity: medium (implied)
- **R17.3** Rule: Price-OI matrix on futures: price up + OI up = long build-up (go long); price up + OI down = short covering (don't trust rally) | Type: intraday/swing | Market: index/stock futures | Timeframe: intraday or daily | Entry: long on long build-up | Stop: number not given | Exit: number not given | Conditions: none | Data needed: futures price + OI | Testable: yes | Claim: short-covering rallies don't sustain | Clarity: medium
- **R17.4** Rule: Don't short against OI resistance right after positive results | Type: swing | Market: F&O stocks | Timeframe: event | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: results day | Data needed: results calendar, OI | Testable: partly | Claim: resistance more likely to break | Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** The "change in OI beats total OI intraday" idea is the useful bit. Numbers as heard are internally inconsistent (call +21.97 lakh vs "31,000 more"), so the threshold for "meaningfully higher" is not defined. Needs intraday OI snapshots, which are harder to get historically.

---

### Video 18: Why Every Central Bank Is Suddenly Buying Gold? | The Money Map | Dirty Ledger | Ox7Kdcce1WI
Useful: PARTLY

**A. Key points**
1. World gold mine output ~3,500 tonnes/yr (to compare with central bank buying).
2. One central bank went from 14 tonnes in the 90s to 550 tonnes with a stated target of 700 (country not stated in transcript; fits Poland).
3. Est. 57% of 2025 central bank purchases were unreported.
4. One country's gold < 9% of reserves vs 70%+ for US/Germany (country not stated; likely China).
5. Survey: 95% of central banks expect global gold reserves to rise; record 43% plan to increase their own.
6. USD still in ~90% of FX trades.

**B. Rules**
- **R18.1** Rule: Structural bull thesis: official buying is large vs mine supply and partly unreported; underweight EM reserves (<9% gold) have room to buy | Type: macro/investing | Market: Gold | Timeframe: multi-year | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: WGC survey intentions stay high | Data needed: WGC central bank survey, IMF reserves data | Testable: partly | Claim: 57% unreported; 43% plan to add | Clarity: low

**C. Forecasts to track:** Central bank gold reserves keep rising (survey-based, no date). Track WGC annual survey 2027.

**D. Comment:** Background thesis, no trade. Unreported-buying estimate cannot be verified directly, which makes it weak evidence. Use only as context.

---

### Video 19: 3 PM Candle Trading | Big Candle Move Reasons | Option Trading in Stock Market | Pushkar Raj Thakur | P1K4qwXT1hw
Useful: YES

**A. Key points**
1. A sharp move often appears around 3:00 PM, especially near monthly expiry (example: BankNifty monthly expiry 25 Sep, Nifty monthly 26 Sep; looks like 2024).
2. Reason: futures rollover and bulk position cuts at round times; move may come at 3:00, 3:05 or 3:15.
3. Example: Nifty +37 points, then ~57, then ~92 points sustained; the 3:00 5-min candle was 62 points.
4. ATM call bought at 2:59 ~₹44-45 hit ~₹83 (almost doubled); a put roughly halved.
5. Direction: more often upward (speaker's observation), but can reverse and trap; stops get hit due to fast fluctuation; speaker calls it 100% speculative.
6. Option sellers: square off before 3:00 PM. Premiums decay 3:00-3:05/3:06, then may rise 3:06-3:15.
7. Expiry pinning: on expiry day BankNifty likely to settle near a round level (~54,100), both nearby CE and PE going to zero.
8. In a bullish market avoid short trades.

**B. Rules**
- **R19.1** Rule: On monthly expiry day (and day before), expect an outsized 3:00-3:15 PM move; scalp it by buying ATM option at ~2:59 | Type: options (intraday) | Market: Nifty, BankNifty | Timeframe: 1/5-min | Entry: 2:59 PM, ATM CE (up bias) or PE | Stop: number not given (speaker says stops get hit) | Exit: number not given (example ~doubling) | Conditions: monthly expiry week | Data needed: 1-min index + option data, expiry calendar | Testable: yes | Claim: 50-100 point moves common near monthly expiry; up more often | Clarity: medium
- **R19.2** Rule: Option sellers exit before 3:00 PM on non-expiry days to avoid premium spikes (3:06-3:15 premiums can rise) | Type: options | Market: Nifty, BankNifty | Timeframe: intraday | Entry: n/a | Stop: n/a | Exit: before 15:00 | Conditions: non-expiry days | Data needed: 1-min option prices | Testable: yes | Claim: premiums fall 3:00-3:06 then may rise | Clarity: medium
- **R19.3** Rule: Expiry-day pin: index tends to settle near a round strike where both CE and PE go to zero | Type: options | Market: Nifty, BankNifty | Timeframe: expiry day | Entry: number not given | Stop: number not given | Exit: expiry | Conditions: expiry day afternoon | Data needed: expiry settlement vs nearest 100/500 strike | Testable: yes | Claim: BankNifty would expire near 54,100 | Clarity: low

**C. Forecasts to track:** none current (example from Sept 2024; expiry weekdays have since changed).

**D. Comment:** Honest framing (speaker says speculative). The testable claim is whether the 3:00-3:30 range is larger on monthly expiry days vs normal days and whether direction is biased up. Note NSE/BSE expiry days and lot rules changed after 2024, so retest on new calendar.

---

## 1. Top 10 most promising rules

1. **R10.1/R10.2 (34 EMA + RSI 50 ATM weekly selling, 9:20-15:00)**: fully mechanical, entry/exit/time all defined; easy to backtest on Nifty and Sensex.
2. **R15.1 (BankNifty 30-min ORB, 3-min close, sell ATM opposite side, +30 pts)**: precise trigger and target; long history available; only stop needs fixing (use Video 12's 50 pts).
3. **R7.1 (Nifty monthly 1x2 put ratio, 25-delta long, -400/-800 shorts)**: concrete strikes, cost, margin, profit-booking and exit rules; good positional income candidate.
4. **R5.1 (30 DTE credit spreads at 70-80% POP)**: defined DTE, strike and width; maps directly to Nifty monthly; need to add a stop to make expectancy positive.
5. **R1.1/R1.2 (VWAP HLC3 + 9/21 EMA + engulfing, 1:3)**: all three conditions codable; 60% at 1:3 claim is easy to verify or kill.
6. **R9.1 (delivery % > 60% for 3-4 days)**: unique, cheap data (bhavcopy), simple filter for swing/long-term entries.
7. **R3.2 (VWAP band mean reversion after first hour, target VWAP)**: classic and codable; good to compare with R3.1 under a VWAP-slope regime filter.
8. **R17.1 (intraday change-in-OI dominance at strike + failed breakout)**: smart fake-breakout filter; harder data but potentially high value.
9. **R13.1 (Lynch: 20-25% growth, PEG <= 1, inst. < 20%, low debt)**: screenable on Indian stocks; long-term investing benchmark.
10. **R19.1 (monthly expiry 3 PM move)**: simple event study on 1-min data; tells whether a time-of-day edge exists.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_04,900g8oVHg_Y,"Best EMA + VWAP Strategy | Best Intraday Trading Strategy for NIFTY & BANKNIFTY","Buy CALL when price > VWAP(HLC3), 9 EMA >= 21 EMA and strong green candle closes above prior red candle high",options,"Nifty, BankNifty options",1-min,"Close of engulfing candle","Low of entry candle","Target 1:3 RR","All 3 conditions; strike number not given","1-min OHLCV, VWAP, 9/21 EMA, option prices",yes,"60%+ accuracy",high
Packet_2026-12-05_04,900g8oVHg_Y,"Best EMA + VWAP Strategy | Best Intraday Trading Strategy for NIFTY & BANKNIFTY","Buy PUT when price < VWAP, 9 EMA < 21 EMA and strong red candle closes below prior green candle low",options,"Nifty, BankNifty options",1-min,"Close of red engulfing candle","High of entry candle","Target 1:3 RR","Never buy put above VWAP","1-min OHLCV, VWAP, 9/21 EMA, option prices",yes,"60%+ accuracy",high
Packet_2026-12-05_04,99WmwCaaaYc,"Gold Is Crashing. Central Banks Are Buying It Anyway | Stanley Druckenmiller","Gold pressured when US 10Y > 5% and real yield rising",macro,Gold,daily,"Number not given (avoid/short while 10Y > 5%)",number not given,"Number not given (when yields fall)","10Y > 5%, 10Y real yield up","Gold daily, US10Y, 10Y TIPS",yes,"Gold -3% on day 10Y re-crossed 5%; real yield 2.63% to 2.86% Nov 6-12",medium
Packet_2026-12-05_04,99WmwCaaaYc,"Gold Is Crashing. Central Banks Are Buying It Anyway | Stanley Druckenmiller","Speculator net long near 20Y average = no washout yet",macro,Gold futures,weekly,number not given,number not given,number not given,"COT net long vs 20Y average",CFTC COT,partly,"~104000 contracts near 20Y avg",low
Packet_2026-12-05_04,99WmwCaaaYc,"Gold Is Crashing. Central Banks Are Buying It Anyway | Stanley Druckenmiller","Bullish gold regime when yields fall while central bank buying stays strong",macro,Gold,monthly,"When 10Y starts falling (level not given)",number not given,number not given,"CB buying up YoY (42% YoY quarter claim)","WGC CB demand, US10Y",partly,none,low
Packet_2026-12-05_04,9LNiDc1KTH8,"(title not given)","VWAP + prior-day S/R confluence; reclaim within first 4-6 candles; trade strong rejection candle",intraday,"Stocks/index",5-min,"Close of strong red candle below VWAP at resistance or bullish hammer at support","Above signal high (short) / below swing low (long)","2R target","VWAP near prior-day S/R","5-min OHLCV, VWAP, prior-day levels",yes,none,medium
Packet_2026-12-05_04,9LNiDc1KTH8,"(title not given)","VWAP band mean reversion after first hour, target VWAP",intraday,"Stocks/index",5-min,"Close of large-body candle closing near extreme at band (band multiplier not given)","Above candle high / above resistance",VWAP,"Skip first hour","5-min OHLCV, VWAP SD bands",yes,"66% within 1SD, 95% within 2SD",medium
Packet_2026-12-05_04,9LNiDc1KTH8,"(title not given)","No longs when price too far above VWAP, no shorts too far below",intraday,Any,intraday,n/a,n/a,n/a,"Too far not quantified","VWAP, bands",partly,none,low
Packet_2026-12-05_04,BvmDe9DHSbA,"How I Generate Monthly Income With Credit Spreads (Full Free System)","Sell put credit spread ~30 DTE, short strike 70-80% POP (delta 0.20-0.30), 5-point width",options,"US stocks; adaptable to Nifty monthly",~30 DTE,"Open at ~30 DTE","Number not given (max loss = width - credit)","Hold to expiry; early exit not given","Bullish/neutral view","Option chain with delta/POP, IV history",yes,"~25% return on risk in ~23 days at ~76% POP; one trade 36% in a month",high
Packet_2026-12-05_04,BvmDe9DHSbA,"How I Generate Monthly Income With Credit Spreads (Full Free System)","Sell call credit spread ~30 DTE, short strike above price at 70-80% POP",options,"US stocks / index",~30 DTE,"Short strike above price","Number not given",Expiry,"Bearish/neutral view",Option chain,yes,none,high
Packet_2026-12-05_04,BvmDe9DHSbA,"How I Generate Monthly Income With Credit Spreads (Full Free System)","Prefer two sequential ~30 DTE spreads over one ~70 DTE spread",options,Any,"30 vs 70 DTE",n/a,n/a,n/a,"Same strikes/width","Historical option prices by DTE",yes,"$230 vs $167 example",high
Packet_2026-12-05_04,BvmDe9DHSbA,"How I Generate Monthly Income With Credit Spreads (Full Free System)","Use multiple spreads instead of one naked put to cap tail loss",options,Any,n/a,n/a,"Width-capped",n/a,none,Option chain,yes,"Max loss $1350 vs $2492 on AMD",high
Packet_2026-12-05_04,EITmOSIhzn4,"OPTION CHAIN Ka Hidden Formula | Market Ka Agla Move Pakdo","Highest call OI strikes = resistance, highest put OI strikes = support for next day",intraday,Nifty,daily,"Buy near top put-OI strike in bullish market (e.g. 23500/23400)",number not given,"Number not given (call-OI resistance implied)","Current expiry; levels valid if OI maintained","EOD strike-wise OI, intraday spot",yes,none,medium
Packet_2026-12-05_04,EITmOSIhzn4,"OPTION CHAIN Ka Hidden Formula | Market Ka Agla Move Pakdo","Total put OI > total call OI = bullish bias",other,Nifty,daily,n/a,n/a,n/a,"Current expiry","Option chain OI sums / PCR",yes,none,medium
Packet_2026-12-05_04,ELDQpuP65Wo,"(title not given)","Monthly 1x2 put ratio: buy ~25-delta PE, sell PE 400 pts lower, sell another PE 400 pts further for ~zero cost",options,Nifty monthly options,monthly,"Buy 23600 PE (Rs172), sell 23200 PE (Rs103.8), sell 22800 PE (Rs62.5) or 22700","Adjust if spot hits lower short strike; lower breakeven ~22247","Book half at 1.5-2% of capital; close long PE after ~50% time if market rises; close short at ~Rs5","Margin ~Rs45k per set; optional far weekly put hedge","Nifty monthly option chain with delta, margin calculator",yes,"~3.5-3.7% per month",high
Packet_2026-12-05_04,ELDQpuP65Wo,"(title not given)","Exit short option legs when premium <= Rs5",options,Nifty,any,n/a,n/a,"Premium <= Rs5",none,Option prices,yes,none,high
Packet_2026-12-05_04,FNJbma4DcR4,"Gold Prices: Why I Believe They're Going Much Higher","Accumulate gold after ~30% drawdown from ATH while CB buying rises",investing,"Gold ETF/SGB/physical",long term,"~30% below ATH",number not given,number not given,"CB buying up YoY","Gold price history, WGC data",yes,"99% chance higher long term",medium
Packet_2026-12-05_04,FNJbma4DcR4,"Gold Prices: Why I Believe They're Going Much Higher","Expect gold dips during margin-call episodes in other assets, then recovery",macro,Gold,days-weeks,number not given,number not given,number not given,"Equity crash / margin calls","Gold vs equity drawdowns",partly,none,low
Packet_2026-12-05_04,GJS6JUwWnYk,"Before Buying Any Stock, Check This NSE Data First","Buy filter: delivery % > 60% for 3-4 consecutive days",investing,NSE cash stocks,daily,"After 3-4 days > 60% (price trigger not given)",number not given,number not given,"Persistent delivery %","NSE bhavcopy delivery data",yes,none,high
Packet_2026-12-05_04,GJS6JUwWnYk,"Before Buying Any Stock, Check This NSE Data First","Avoid for long-term holding when delivery % stays below 35-40%",investing,NSE cash stocks,daily,n/a,n/a,n/a,"Many days (not quantified)","NSE bhavcopy delivery data",yes,"Lower long-term return possible",medium
Packet_2026-12-05_04,HPX_7PfjFe8,"Simple & Powerful Options Selling Strategy | Gap Up & Gap Down ki No Tension","Sell ATM weekly PE when 5-min candle fully above 34 EMA and RSI(14) > 50",options,"Nifty, Sensex weekly options",5-min,"Close of first candle fully above EMA with RSI > 50, 9:20-15:00","Candle close below 34 EMA or RSI < 50","Same as stop or 15:00 hard exit","Max 3-4 trades/day","5-min index OHLC, ATM option prices",yes,"Theta and delta both favor",high
Packet_2026-12-05_04,HPX_7PfjFe8,"Simple & Powerful Options Selling Strategy | Gap Up & Gap Down ki No Tension","Sell ATM weekly CE when 5-min candle fully below 34 EMA and RSI(14) < 50",options,"Nifty, Sensex weekly options",5-min,"Close of candle fully below EMA with RSI < 50","Close above EMA or RSI > 50","Same or 15:00","Max 3-4 trades/day; mirror implied","5-min index OHLC, ATM option prices",yes,none,medium
Packet_2026-12-05_04,HndaLYywJn4,"Central Banks Are Buying Gold... So Why Is It Falling?","Buy gold when US 10Y closes below 5%",macro,Gold,daily,"10Y < 5%",number not given,number not given,"Fed not signalling more hikes","US10Y, gold daily",yes,"Quite positive for gold (StoneX)",medium
Packet_2026-12-05_04,HndaLYywJn4,"Central Banks Are Buying Gold... So Why Is It Falling?","TIPS real yield ~3% = gold headwind; falling real yield = tailwind",macro,Gold,weekly,number not given,number not given,number not given,"Real yield trend (2.65-2.84%)",10Y TIPS yield,yes,none,medium
Packet_2026-12-05_04,HndaLYywJn4,"Central Banks Are Buying Gold... So Why Is It Falling?","Hawkish Fed surprise triggers leveraged gold liquidation",macro,"Gold, gold ETFs",daily,number not given,number not given,number not given,"High leveraged positioning","Gold daily, ETF volume",partly,"-9% spot, -11% futures on Jan 30",low
Packet_2026-12-05_04,IKn_wIuQFMc,"9.45 se pehle Entry mat lena | 30 MIN OPTION TRADING STRATEGY","30-min ORB: high break sell ATM PE, low break sell ATM CE",options,"BankNifty (implied) / Nifty",30-min range,"Break of 9:15-9:45 high/low","40-50 premium pts or opposite side of first 30-min candle","+30 premium pts","No entry before 9:45","1/3-min index OHLC, ATM option prices",yes,"30 points daily; 2 of 3 backtest wins",high
Packet_2026-12-05_04,IbfTo61DCvw,"Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street","Buy 20-25% EPS growers in slow industry with niche at P/E <= growth",investing,Stocks,multi-year,"Growth 20-25%, PEG <= 1, institutional holding < 20%","None (no 10% stop)","Sell signs per Lynch","Low/falling debt","EPS growth, P/E, shareholding, balance sheet",yes,"12-15%/yr after costs target",high
Packet_2026-12-05_04,IbfTo61DCvw,"Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street","Exclude: 25-50% revenue from one customer, P/E ~40, overvalued assets with high debt",investing,Stocks,long term,n/a,n/a,n/a,"Annual report data","Customer disclosure, P/E, D/E",partly,none,medium
Packet_2026-12-05_04,IbfTo61DCvw,"Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street","Sell fast grower when P/E > 30 with 15-20% forward growth, sales -3% qtr, execs leave, or consensus euphoria",investing,Stocks,long term,n/a,n/a,"Any listed sign","40 analysts buy, 60% institutional = sell sign","P/E, estimates, quarterly sales, ownership",partly,none,medium
Packet_2026-12-05_04,IbfTo61DCvw,"Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street","Stalwarts (10-12% EPS growth): take profit after 30-50% gain in 1-2 years or P/E 15 vs peers 11-12",investing,Large caps,1-2 years,number not given,none,"+30-50% or relative P/E premium",none,"EPS growth, peer P/E",yes,none,high
Packet_2026-12-05_04,IbfTo61DCvw,"Peter Lynch: How to Make Money in the Stock Market | One Up On Wall Street","No fixed 10% stop; add at -25% if story intact",investing,Stocks,long term,"Add at -25%",none,"Story breaks","Fundamentals unchanged","Price and fundamentals",partly,none,medium
Packet_2026-12-05_04,IdfLK-sLjsA,"This VWAP + Pivot Strategy Works Every Single Day on Stocks","5-min close beyond R1/S1 classic pivot with VWAP confirmation, target next pivot",intraday,"NSE stocks cash/futures",5-min,"Close above R1 / below S1; VWAP condition not given",number not given,"Next pivot level or prev-day close","Fixed watchlist 3-4 stocks","Daily HLC, 5-min OHLCV, VWAP",yes,"Works every day (title)",low
Packet_2026-12-05_04,N_E3A4DGKeg,"BEST OPTION SELLING STRATEGY FOR INTRADAY | DEEPAK WADHWA","BankNifty 30-min ORB on 3-min close: high break short ATM PE, low break short ATM CE",options,BankNifty,"30-min range, 3-min trigger","3-min close beyond 9:15-9:45 range","Number not given here (Video IKn_wIuQFMc: 40-50 pts)","+30 premium pts; stop for day after target","Max 2 trades, second only on opposite break","3-min BankNifty OHLC, ATM option prices",yes,"30 points daily; profitable 3-4 years",high
Packet_2026-12-05_04,OFbl_R4dB6k,"Kam paison mein Option Selling kaise karein? Option Selling For Beginners","Sell far OTM option in trend direction (PE in uptrend, CE in downtrend)",options,"Nifty, BankNifty",number not given,"Far OTM, premium ~Rs5-8 (transcript may be wrong)",number not given,"Expiry / decay","Trend method not given",Option chain history,partly,"Sellers win 70-80% of time; ~2%/month realistic",low
Packet_2026-12-05_04,OrHZKlzo9ck,"(title not given)","If intraday change in call OI > change in put OI at strike, short on close back below it",options,Nifty,5-min,"5-min close back below strike after failed breakout","Number not given","Number not given","Change in OI since 9:15 at that strike","Intraday strike-wise OI snapshots, 5-min OHLC",yes,"Avoids fake breakouts",medium
Packet_2026-12-05_04,OrHZKlzo9ck,"(title not given)","If change in put OI > change in call OI at strike, long on close back above it",options,Nifty,5-min,"Close back above strike","Number not given","Number not given","Mirror implied","Intraday OI snapshots, 5-min OHLC",yes,none,medium
Packet_2026-12-05_04,OrHZKlzo9ck,"(title not given)","Price up + OI up = long build-up (long); price up + OI down = short covering (don't trust)",futures,"Index/stock futures","intraday or daily","Long on long build-up",number not given,number not given,none,"Futures price + OI",yes,"Short covering rallies don't sustain",medium
Packet_2026-12-05_04,OrHZKlzo9ck,"(title not given)","Don't short against OI resistance right after positive results",swing,F&O stocks,event,n/a,n/a,n/a,"Results day","Results calendar, OI",partly,"Resistance more likely to break",medium
Packet_2026-12-05_04,Ox7Kdcce1WI,"Why Every Central Bank Is Suddenly Buying Gold? | The Money Map","Structural gold bull: CB buying large vs ~3500t mine supply, partly unreported; low-gold reserve holders can add",macro,Gold,multi-year,number not given,number not given,number not given,"WGC survey intentions high","WGC CB survey, IMF reserves",partly,"57% of 2025 CB buying unreported; 43% plan to add",low
Packet_2026-12-05_04,P1K4qwXT1hw,"3 PM Candle Trading | Big Candle Move Reasons | Option Trading in Stock Market","Monthly expiry: buy ATM option at 2:59 PM for 3:00-3:15 rollover move",options,"Nifty, BankNifty","1/5-min","2:59 PM ATM CE (up bias) or PE","Number not given","Number not given (example ~2x premium)","Monthly expiry day / day before","1-min index + option data, expiry calendar",yes,"50-100 pt moves common near monthly expiry; up more often",medium
Packet_2026-12-05_04,P1K4qwXT1hw,"3 PM Candle Trading | Big Candle Move Reasons | Option Trading in Stock Market","Option sellers exit before 3:00 PM on non-expiry days",options,"Nifty, BankNifty",intraday,n/a,n/a,"Before 15:00","Non-expiry days","1-min option prices",yes,"Premiums fall 3:00-3:06 then may rise to 3:15",medium
Packet_2026-12-05_04,P1K4qwXT1hw,"3 PM Candle Trading | Big Candle Move Reasons | Option Trading in Stock Market","Expiry-day pin near round strike where both CE and PE go to zero",options,"Nifty, BankNifty",expiry day,number not given,number not given,Expiry,"Expiry afternoon","Settlement vs nearest round strike",yes,"BankNifty near 54100",low
```

ALL VIDEOS DONE: 19
